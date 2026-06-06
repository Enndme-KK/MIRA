from __future__ import annotations

import logging
from functools import wraps
from typing import Callable

from flask import g, jsonify, request
from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer

from .config import settings

logger = logging.getLogger("auth")


def require_admin(fn: Callable):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        uid = get_current_user_id()
        if uid is None:
            return jsonify({"error": "unauthorized"}), 401
        from ..db.models import UserAccount
        from ..db.session import get_db

        db = get_db()
        user = db.query(UserAccount).filter(UserAccount.id == int(uid)).one_or_none()
        if user is None:
            # token 仍有效但账号已被删除/不存在：强制失效
            return jsonify({"error": "unauthorized"}), 401
        if not bool(getattr(user, "is_admin", False)):
            return jsonify({"error": "forbidden"}), 403
        return fn(*args, **kwargs)

    return wrapper


def _serializer() -> URLSafeTimedSerializer:
    return URLSafeTimedSerializer(settings.auth_secret_key, salt="mira-auth")


def create_access_token(user_id: int) -> str:
    return _serializer().dumps({"uid": int(user_id)})


def verify_access_token(token: str | None) -> int | None:
    if not token:
        return None
    try:
        data = _serializer().loads(token, max_age=settings.auth_token_ttl_sec)
    except (BadSignature, SignatureExpired):
        return None
    uid = data.get("uid")
    try:
        return int(uid)
    except Exception:
        return None


def get_bearer_token() -> str | None:
    auth_header = request.headers.get("Authorization", "")
    if not auth_header:
        return None
    parts = auth_header.split(" ", 1)
    if len(parts) != 2 or parts[0].lower() != "bearer":
        return None
    return parts[1].strip() or None


def get_current_user_id() -> int | None:
    cached = getattr(g, "auth_user_id", None)
    if cached is not None:
        return cached
    uid = verify_access_token(get_bearer_token())
    if uid is not None:
        g.auth_user_id = uid
    return uid


def require_auth(fn: Callable):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        uid = get_current_user_id()
        if uid is None:
            logger.warning("[401 Unauthorized] path=%s method=%s (missing or invalid token)", request.path, request.method)
            return jsonify({"error": "unauthorized"}), 401
        # 额外校验：用户必须仍然存在，否则旧 token 不能继续用
        from ..db.models import UserAccount
        from ..db.session import get_db

        db = get_db()
        user = db.query(UserAccount).filter(UserAccount.id == int(uid)).one_or_none()
        if user is None:
            logger.warning(
                "[401 Unauthorized] path=%s method=%s (user missing, token revoked)",
                request.path,
                request.method,
            )
            return jsonify({"error": "unauthorized"}), 401
        return fn(*args, **kwargs)

    return wrapper
