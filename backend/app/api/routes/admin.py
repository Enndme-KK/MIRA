from __future__ import annotations

import os
import sys
import time
from datetime import datetime, timezone

from flask import Blueprint, current_app, jsonify, request
from sqlalchemy import func, text

from ...core.auth import get_current_user_id, require_admin
from ...core.config import settings
from ...db.models import AdminEvent, EvaluationResult, SessionOwnership, UserAccount
from ...db.session import get_db
from ...services.admin_metrics_service import (
    daily_stats,
    ensure_platform_metrics_row,
    interviews_by_type_today,
    interviews_today_count,
    mask_email,
)
from ...services.activity_tracker import current_concurrent_users, requests_last_60s
from ...services.interview_service import InterviewService
from ...services.rag.runtime import rag_runtime

bp = Blueprint("admin", __name__)


def _iso_utc(dt):
    if dt is None:
        return None
    return dt.isoformat() + "Z" if dt.tzinfo is None else dt.isoformat()


@bp.get("/admin/overview")
@require_admin
def overview():
    db = get_db()
    row = ensure_platform_metrics_row(db)
    total_users = db.query(func.count(UserAccount.id)).scalar() or 0
    return jsonify(
        {
            "current_concurrent": current_concurrent_users(),
            "max_concurrent_users": row.max_concurrent_users,
            "max_concurrent_at": _iso_utc(row.max_concurrent_at),
            "active_interview_sessions": InterviewService.active_session_count(),
            "total_users": int(total_users),
            "interviews_today": interviews_today_count(db),
            "interviews_by_type_today": interviews_by_type_today(db),
            "requests_last_60s": requests_last_60s(),
            "activity_ttl_sec": int(settings.activity_ttl_sec),
            "concurrent_reference_max": max(1, int(settings.admin_concurrent_ring_cap)),
            "server_time_utc": datetime.now(timezone.utc)
            .isoformat()
            .replace("+00:00", "Z"),
        }
    )


@bp.get("/admin/metrics/daily")
@require_admin
def metrics_daily():
    days = int(request.args.get("days") or 7)
    db = get_db()
    dau, interviews = daily_stats(db, days)
    return jsonify({"dau": dau, "interviews": interviews})


@bp.get("/admin/users")
@require_admin
def users_list():
    page = max(1, int(request.args.get("page") or 1))
    page_size = min(max(1, int(request.args.get("page_size") or 20)), 100)
    db = get_db()
    q = db.query(UserAccount).order_by(UserAccount.id.desc())
    total = q.count()
    rows = q.offset((page - 1) * page_size).limit(page_size).all()
    ids = [u.id for u in rows]
    count_map: dict[int, int] = {}
    if ids:
        agg = (
            db.query(SessionOwnership.user_id_fk, func.count(EvaluationResult.id))
            .join(EvaluationResult, EvaluationResult.session_id_fk == SessionOwnership.session_id_fk)
            .filter(SessionOwnership.user_id_fk.in_(ids))
            .group_by(SessionOwnership.user_id_fk)
            .all()
        )
        count_map = {int(uid): int(c) for uid, c in agg}
    items = []
    for u in rows:
        items.append(
            {
                "id": u.id,
                "email_masked": mask_email(u.email),
                "name": (u.name or "")[:32],
                "created_at": _iso_utc(u.created_at),
                "last_seen_at": _iso_utc(u.last_seen_at),
                "interview_count": count_map.get(u.id, 0),
                "is_admin": bool(u.is_admin),
            }
        )
    return jsonify(
        {
            "items": items,
            "page": page,
            "page_size": page_size,
            "total": total,
        }
    )


@bp.get("/admin/system")
@require_admin
def system_status():
    db = get_db()
    try:
        db.execute(text("SELECT 1"))
        db_ok = True
    except Exception:
        db_ok = False
    rag = rag_runtime.status()
    llm_configured = bool((settings.siliconflow_api_key or "").strip())
    return jsonify(
        {
            "uptime_sec": int(time.monotonic() - float(current_app.config.get("MONO_START", time.monotonic()))),
            "python": sys.version.split()[0],
            "pid": os.getpid(),
            "database_ok": db_ok,
            "rag_loaded": bool(rag.get("loaded")),
            "rag_vectors": rag.get("vectors"),
            "llm_configured": llm_configured,
            "env": settings.env,
        }
    )


@bp.get("/admin/events")
@require_admin
def events():
    limit = min(max(int(request.args.get("limit") or 50), 1), 200)
    db = get_db()
    rows = (
        db.query(AdminEvent)
        .order_by(AdminEvent.id.desc())
        .limit(limit)
        .all()
    )
    return jsonify(
        {
            "items": [
                {
                    "id": r.id,
                    "created_at": _iso_utc(r.created_at),
                    "event_type": r.event_type,
                    "message": r.message,
                }
                for r in rows
            ]
        }
    )


@bp.post("/admin/events/log")
@require_admin
def log_event():
    payload = request.get_json(silent=True) or {}
    msg = str(payload.get("message") or "").strip()[:500]
    et = str(payload.get("event_type") or "admin").strip()[:64] or "admin"
    if not msg:
        return jsonify({"error": "message required"}), 400
    db = get_db()
    uid = get_current_user_id()
    from ...services.admin_metrics_service import append_admin_event

    append_admin_event(db, et, f"uid={uid} {msg}")
    return jsonify({"ok": True})
