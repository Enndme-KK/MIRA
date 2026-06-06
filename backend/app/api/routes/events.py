from __future__ import annotations

import logging

from flask import Blueprint, jsonify, request

logger = logging.getLogger("events")

bp = Blueprint("events", __name__)


@bp.post("/events/avatar")
def avatar_event():
    payload = request.get_json(silent=True) or {}
    session_id = payload.get("session_id") or ""
    status = payload.get("status") or ""
    avatar_id = payload.get("avatar_id") or ""
    vcn = payload.get("vcn") or ""
    message = payload.get("message") or ""

    if status == "started":
        logger.info("数字人：启动成功（会话=%s，形象=%s，声音=%s）", session_id, avatar_id, vcn)
    elif status == "error":
        logger.warning("数字人：出错（会话=%s，信息=%s）", session_id, message)
    elif status == "stopped":
        logger.info("数字人：已结束（会话=%s）", session_id)
    else:
        logger.info("数字人：事件（会话=%s，状态=%s）", session_id, status)

    return jsonify({"ok": True})

