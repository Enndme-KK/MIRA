from __future__ import annotations

import json
import logging
from flask import Blueprint, jsonify, request
from sqlalchemy.exc import SQLAlchemyError
from werkzeug.security import check_password_hash, generate_password_hash

from ...core.auth import create_access_token, get_current_user_id, require_auth
from ...db.models import (
    PracticeAnswer,
    PracticeQuestion,
    PracticeSession,
    PracticeUserBankProgress,
    SessionOwnership,
    SkillProfile,
    UserAccount,
    UserActivityDay,
    UserFavorite,
)
from ...db.session import get_db

bp = Blueprint("auth", __name__)
logger = logging.getLogger("auth")


def _user_payload(user: UserAccount) -> dict:
    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "avatar": user.avatar or "/src/assets/images/user.png",
        "is_admin": bool(getattr(user, "is_admin", False)),
        "career_directions": _parse_career_directions(getattr(user, "career_directions", "[]")),
    }


def _parse_career_directions(raw: str | None) -> list[str]:
    if not raw:
        return []
    try:
        data = json.loads(raw)
    except Exception:
        return []
    if not isinstance(data, list):
        return []
    out: list[str] = []
    for item in data:
        text = str(item or "").strip()
        if text and text not in out:
            out.append(text)
    return out


def _normalize_career_directions(value) -> list[str]:
    if not isinstance(value, list):
        return []
    out: list[str] = []
    for item in value:
        text = str(item or "").strip()
        if text and text not in out:
            out.append(text)
    return out


@bp.post("/auth/register")
def register():
    payload = request.get_json(silent=True) or {}
    email = str(payload.get("email") or "").strip().lower()
    password = str(payload.get("password") or "")
    nickname = str(payload.get("nickname") or "新用户").strip() or "新用户"
    if not email:
        return jsonify({"error": "邮箱不能为空"}), 400
    if not password or len(password) < 6:
        return jsonify({"error": "密码至少6位"}), 400
    db = get_db()
    exists = db.query(UserAccount).filter(UserAccount.email == email).one_or_none()
    if exists is not None:
        return jsonify({"error": "该邮箱已注册，请直接登录"}), 400
    user = UserAccount(
        email=email,
        name=nickname,
        password_hash=generate_password_hash(password),
        avatar="/src/assets/images/user.png",
        career_directions=json.dumps(_normalize_career_directions(payload.get("career_directions")), ensure_ascii=False),
    )
    try:
        db.add(user)
        db.commit()
    except SQLAlchemyError as e:
        db.rollback()
        logger.exception("注册失败（数据库错误）: email=%s", email)
        return jsonify({"error": "注册失败，请稍后重试"}), 500
    logger.info("Registered user: email=%s id=%s", email, user.id)
    token = create_access_token(user.id)
    return jsonify({"token": token, "user": _user_payload(user)})


@bp.post("/auth/login")
def login():
    payload = request.get_json(silent=True) or {}
    email = str(payload.get("email") or "").strip().lower()
    password = str(payload.get("password") or "")
    if not email or not password:
        return jsonify({"error": "账号或密码不能为空"}), 400
    db = get_db()
    user = db.query(UserAccount).filter(UserAccount.email == email).one_or_none()
    if user is None:
        logger.warning("登录失败: 账号不存在 email=%s", email)
        return jsonify({"error": "账号不存在，请先注册"}), 400
    if not check_password_hash(user.password_hash, password):
        logger.warning("登录失败: 密码错误 email=%s", email)
        return jsonify({"error": "密码错误，请重试"}), 400
    logger.info("Login success: email=%s id=%s", email, user.id)
    token = create_access_token(user.id)
    return jsonify({"token": token, "user": _user_payload(user)})


@bp.put("/user/profile")
@require_auth
def update_profile():
    payload = request.get_json(silent=True) or {}
    db = get_db()
    uid = get_current_user_id()
    user = db.query(UserAccount).filter(UserAccount.id == uid).one_or_none()
    if user is None:
        return jsonify({"error": "用户不存在"}), 404

    if "nickname" in payload:
        nickname = str(payload.get("nickname") or "").strip()
        if nickname:
            user.name = nickname

    if "avatar" in payload:
        avatar = str(payload.get("avatar") or "").strip()
        user.avatar = avatar or "/src/assets/images/user.png"

    if "career_directions" in payload:
        user.career_directions = json.dumps(
            _normalize_career_directions(payload.get("career_directions")),
            ensure_ascii=False,
        )

    try:
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        logger.exception("更新用户资料失败: id=%s", uid)
        return jsonify({"error": "更新失败，请稍后重试"}), 500

    return jsonify({"user": _user_payload(user)})


@bp.get("/auth/me")
@require_auth
def me():
    uid = get_current_user_id()
    db = get_db()
    user = db.query(UserAccount).filter(UserAccount.id == uid).one_or_none()
    if user is None:
        # token 仍有效但用户已被删除/不存在，按未授权处理，促使前端清理本地 token
        return jsonify({"error": "unauthorized"}), 401
    return jsonify({"user": _user_payload(user)})


@bp.delete("/auth/account")
@require_auth
def delete_account():
    """
    注销账号：删除 user_accounts 记录，并清理与用户强关联的数据。
    注意：面试会话（interview_sessions）可能被多方引用，这里仅移除 ownership 关联，不强删会话本体。
    """
    uid = get_current_user_id()
    db = get_db()
    user = db.query(UserAccount).filter(UserAccount.id == uid).one_or_none()
    if user is None:
        return jsonify({"error": "unauthorized"}), 401

    try:
        # 1) 专项训练（practice_*）
        session_ids = [sid for (sid,) in db.query(PracticeSession.id).filter(PracticeSession.user_id_fk == uid).all()]
        if session_ids:
            db.query(PracticeAnswer).filter(PracticeAnswer.session_id_fk.in_(session_ids)).delete(synchronize_session=False)
            db.query(PracticeQuestion).filter(PracticeQuestion.session_id_fk.in_(session_ids)).delete(synchronize_session=False)
            db.query(PracticeSession).filter(PracticeSession.id.in_(session_ids)).delete(synchronize_session=False)

        db.query(PracticeUserBankProgress).filter(PracticeUserBankProgress.user_id_fk == uid).delete(synchronize_session=False)

        # 2) 用户画像/活跃/收藏
        db.query(SkillProfile).filter(SkillProfile.user_id_fk == uid).delete(synchronize_session=False)
        db.query(UserActivityDay).filter(UserActivityDay.user_id_fk == uid).delete(synchronize_session=False)
        db.query(UserFavorite).filter(UserFavorite.user_id_fk == uid).delete(synchronize_session=False)

        # 3) 面试 ownership（不删会话本体）
        db.query(SessionOwnership).filter(SessionOwnership.user_id_fk == uid).delete(synchronize_session=False)

        # 4) 最后删除用户
        db.delete(user)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        logger.exception("注销账号失败: id=%s", uid)
        return jsonify({"error": "注销失败，请稍后重试"}), 500

    logger.info("Account deleted: id=%s email=%s", uid, user.email)
    return jsonify({"ok": True})
