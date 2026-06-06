from __future__ import annotations

from datetime import datetime

from flask import Blueprint, jsonify
from sqlalchemy.exc import IntegrityError

from ...core.auth import get_current_user_id, require_auth
from ...db.models import UserAccount, UserActivityDay
from ...db.session import get_db
from ...services.activity_tracker import record_authenticated_user, utc_today

bp = Blueprint("activity", __name__)


@bp.post("/activity/ping")
@require_auth
def ping():
    uid = int(get_current_user_id())
    db = get_db()
    record_authenticated_user(uid)
    u = db.query(UserAccount).filter(UserAccount.id == uid).one_or_none()
    if u is not None:
        u.last_seen_at = datetime.utcnow()
    day = utc_today()
    db.add(UserActivityDay(user_id_fk=uid, activity_date=day))
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
    return jsonify({"ok": True})
