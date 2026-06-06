from __future__ import annotations

import json
from datetime import timezone
from flask import Blueprint, jsonify, request
from sqlalchemy.exc import SQLAlchemyError

from ...core.auth import get_current_user_id, require_auth
from ...db.models import EvaluationResult, InterviewMessage, InterviewSession, SessionOwnership
from ...db.session import get_db
from ...services.session_owner_service import get_or_create_owned_session, get_owned_session

from ...services.interview_service import InterviewService

bp = Blueprint("interview", __name__)


def _json_or_default(raw: str | None, default):
    if not raw:
        return default
    try:
        return json.loads(raw)
    except Exception:
        return default


def _utc_iso_z(dt) -> str | None:
    """Naive DB datetimes are UTC (see models default=datetime.utcnow)."""
    if dt is None:
        return None
    if dt.tzinfo is None:
        u = dt.replace(tzinfo=timezone.utc)
    else:
        u = dt.astimezone(timezone.utc)
    return u.isoformat().replace("+00:00", "Z")


@bp.post("/interview/chat")
@require_auth
def chat():
    payload = request.get_json(silent=True) or {}
    messages = payload.get("messages") or []
    session_id = (payload.get("session_id") or "").strip() or None
    mode = (payload.get("mode") or "interview").strip() or "interview"
    persist_history = bool(payload.get("persist_history", mode == "assistant"))
    job = (payload.get("job") or "").strip() or None
    if not isinstance(messages, list) or len(messages) == 0:
        return jsonify({"error": "messages must be a non-empty list"}), 400

    user_id = int(get_current_user_id())
    db = get_db()
    if session_id and mode == "interview":
        try:
            owned = get_or_create_owned_session(db, user_id=user_id, session_id=session_id, job=job)
            if owned is None:
                return jsonify({"error": "forbidden"}), 403
            db.commit()
        except SQLAlchemyError:
            db.rollback()
            return jsonify({"error": "session claim failed"}), 500

    svc = InterviewService()
    res = svc.respond(messages=messages, mode=mode, session_id=session_id, job=job)

    # 仅 AI 助手保留长期历史；面试会话不落库，避免长期记忆
    if session_id and persist_history and mode == "assistant":
        try:
            s = get_or_create_owned_session(db, user_id=user_id, session_id=session_id, job=job)
            if s is None:
                return jsonify({"error": "forbidden"}), 403

            # persist only the last exchange (avoid duplicating full history each request)
            last_user = next((m for m in reversed(messages) if m.get("role") == "user"), None)
            if last_user and last_user.get("content"):
                db.add(InterviewMessage(session_id_fk=s.id, role="user", content=str(last_user["content"])))
            db.add(InterviewMessage(session_id_fk=s.id, role="assistant", content=res.reply))
            db.commit()
        except SQLAlchemyError:
            db.rollback()

    return jsonify(
        {
            "reply": res.reply,
            "sources": res.sources,
            "model": res.model,
            "used_kb": res.used_kb,
            "stage": res.stage,
            "question_count": res.question_count,
            "total_questions": res.total_questions,
            "target_job": res.target_job,
        }
    )


@bp.get("/interview/history")
@require_auth
def history():
    """
    按 session_id 返回该会话的全部历史消息，供前端刷新后恢复上下文。
    """
    session_id = (request.args.get("session_id") or "").strip()
    mode = (request.args.get("mode") or "assistant").strip() or "assistant"
    if not session_id:
        return jsonify({"error": "session_id is required"}), 400

    if mode != "assistant":
        return jsonify({"messages": [], "job": None})

    db = get_db()
    user_id = int(get_current_user_id())
    s = get_owned_session(db, user_id=user_id, session_id=session_id)
    if s is None:
        return jsonify({"messages": [], "job": None})

    msgs = (
        db.query(InterviewMessage)
        .filter(InterviewMessage.session_id_fk == s.id)
        .order_by(InterviewMessage.id.asc())
        .all()
    )
    return jsonify(
        {
            "job": s.job,
            "messages": [{"role": m.role, "content": m.content} for m in msgs],
        }
    )


@bp.post("/interview/extend")
@require_auth
def extend():
    payload = request.get_json(silent=True) or {}
    session_id = (payload.get("session_id") or "").strip() or None
    count = int(payload.get("count") or 6)
    if not session_id:
        return jsonify({"error": "session_id is required"}), 400

    db = get_db()
    user_id = int(get_current_user_id())
    owned = get_owned_session(db, user_id=user_id, session_id=session_id)
    if owned is None:
        return jsonify({"error": "forbidden"}), 403
    svc = InterviewService()
    total = svc.extend_questions(session_id=session_id, count=count)
    return jsonify({"ok": True, "total_questions": total})


@bp.post("/interview/end")
@require_auth
def end():
    payload = request.get_json(silent=True) or {}
    session_id = (payload.get("session_id") or "").strip() or None
    if not session_id:
        return jsonify({"error": "session_id is required"}), 400
    db = get_db()
    user_id = int(get_current_user_id())
    owned = get_owned_session(db, user_id=user_id, session_id=session_id)
    if owned is None:
        return jsonify({"error": "forbidden"}), 403
    InterviewService().clear_state(session_id=session_id)
    return jsonify({"ok": True})


@bp.get("/interview/records")
@require_auth
def records():
    """
    返回历史面试记录（真实数据），前端可与 mock 数据合并展示。
    """
    limit = min(max(int(request.args.get("limit") or 50), 1), 200)
    db = get_db()
    user_id = int(get_current_user_id())
    evaluation_rows = (
        db.query(EvaluationResult)
        .join(InterviewSession, InterviewSession.id == EvaluationResult.session_id_fk)
        .join(SessionOwnership, SessionOwnership.session_id_fk == InterviewSession.id)
        .filter(SessionOwnership.user_id_fk == user_id)
        .order_by(EvaluationResult.created_at.desc())
        .limit(limit)
        .all()
    )
    result = []
    for eval_item in evaluation_rows:
        s = db.query(InterviewSession).filter(InterviewSession.id == eval_item.session_id_fk).one_or_none()
        if s is None:
            continue
        messages = (
            db.query(InterviewMessage)
            .filter(InterviewMessage.session_id_fk == s.id)
            .order_by(InterviewMessage.id.asc())
            .all()
        )
        dimensions = {}
        if eval_item and eval_item.dimensions_json:
            try:
                dimensions = json.loads(eval_item.dimensions_json)
            except Exception:
                dimensions = {}
        user_msgs = [m for m in messages if m.role == "user"]
        duration_sec = getattr(eval_item, "duration_sec", None) if eval_item else None
        fluency_report = _json_or_default(getattr(eval_item, "fluency_json", None), {})
        emotion_report = _json_or_default(getattr(eval_item, "emotion_json", None), {})
        emotion_counts = _json_or_default(getattr(eval_item, "emotion_counts_json", None), {})
        next_plan = (getattr(eval_item, "next_plan", None) or "").strip()
        result.append(
            {
                "session_id": s.session_id,
                "job": s.job,
                "created_at": _utc_iso_z(eval_item.created_at),
                "date": eval_item.created_at.strftime("%Y-%m-%d"),
                "time": eval_item.created_at.strftime("%H:%M"),
                "rounds": len(user_msgs),
                "transcript": [{"role": m.role, "content": m.content} for m in messages],
                "total": eval_item.total if eval_item else None,
                "reasoning": eval_item.reasoning if eval_item else "",
                "dimensions": dimensions,
                "interview_type": eval_item.interview_type if eval_item else "video",
                "status": eval_item.status if eval_item else "ok",
                "pdf_path": eval_item.pdf_path if eval_item else "",
                "duration_sec": duration_sec,
                "duration": int(duration_sec / 60) if duration_sec is not None and duration_sec > 0 else 0,
                "next_plan": next_plan,
                "fluency_report": fluency_report,
                "emotion_report": emotion_report,
                "emotion_counts": emotion_counts,
            }
        )
    return jsonify({"records": result})


@bp.delete("/interview/records/<session_id>")
@require_auth
def delete_record(session_id: str):
    sid = (session_id or "").strip()
    if not sid:
        return jsonify({"error": "session_id is required"}), 400
    db = get_db()
    user_id = int(get_current_user_id())
    s = get_owned_session(db, user_id=user_id, session_id=sid)
    if s is None:
        return jsonify({"ok": True, "deleted": False})
    db.delete(s)
    db.commit()
    return jsonify({"ok": True, "deleted": True, "session_id": sid})
