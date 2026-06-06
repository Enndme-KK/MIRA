from __future__ import annotations

import logging
import threading
import time
from datetime import datetime, time, timezone
from zoneinfo import ZoneInfo

from sqlalchemy import Date as SA_Date, cast, func
from sqlalchemy.orm import Session

from ..db.models import AdminEvent, EvaluationResult, PlatformMetrics, UserActivityDay
from .activity_tracker import current_concurrent_users, get_mem_max_concurrent, set_mem_max_concurrent

logger = logging.getLogger("app")

_peak_lock = threading.Lock()
_peak_last_mono = 0.0


def append_admin_event(db: Session, event_type: str, message: str) -> None:
    try:
        db.add(AdminEvent(event_type=event_type[:64], message=message[:512]))
        db.commit()
    except Exception:
        db.rollback()
        logger.warning("append_admin_event failed", exc_info=True)


def try_maybe_update_peak_throttled(db: Session) -> None:
    global _peak_last_mono
    with _peak_lock:
        now = time.monotonic()
        if now - _peak_last_mono < 2.0:
            return
        _peak_last_mono = now
    try:
        maybe_update_concurrency_peak(db)
    except Exception:
        logger.debug("peak update skipped", exc_info=True)


def maybe_update_concurrency_peak(db: Session) -> None:
    cur = current_concurrent_users()
    row = db.query(PlatformMetrics).filter(PlatformMetrics.id == 1).one_or_none()
    if row is None:
        row = PlatformMetrics(
            id=1,
            max_concurrent_users=cur,
            max_concurrent_at=datetime.utcnow() if cur > 0 else None,
        )
        db.add(row)
        try:
            db.commit()
        except Exception:
            db.rollback()
            return
        set_mem_max_concurrent(cur)
        if cur > 0:
            append_admin_event(db, "peak_concurrent", f"初始化并发峰值记录：{cur}")
        return

    mem = get_mem_max_concurrent()
    if mem is None:
        set_mem_max_concurrent(row.max_concurrent_users)
        mem = row.max_concurrent_users

    if cur > row.max_concurrent_users:
        row.max_concurrent_users = cur
        row.max_concurrent_at = datetime.utcnow()
        try:
            db.commit()
        except Exception:
            db.rollback()
            return
        set_mem_max_concurrent(cur)
        append_admin_event(db, "peak_concurrent", f"并发峰值更新为 {cur}")


def ensure_platform_metrics_row(db: Session) -> PlatformMetrics:
    row = db.query(PlatformMetrics).filter(PlatformMetrics.id == 1).one_or_none()
    if row is None:
        row = PlatformMetrics(id=1, max_concurrent_users=0, max_concurrent_at=None)
        db.add(row)
        db.commit()
    return row


def _china_today_start_utc_naive() -> datetime:
    """中国时区「今天 0 点」转为 naive UTC，与 evaluation_results.created_at（utcnow）对齐。"""
    cn_now = datetime.now(ZoneInfo("Asia/Shanghai"))
    cn_mid = datetime.combine(cn_now.date(), time.min, tzinfo=ZoneInfo("Asia/Shanghai"))
    return cn_mid.astimezone(timezone.utc).replace(tzinfo=None)


def mask_email(email: str) -> str:
    e = (email or "").strip()
    if not e or "@" not in e:
        return "***"
    local, domain = e.split("@", 1)
    if len(local) <= 1:
        return f"*@{domain}"
    return f"{local[0]}***@{domain}"


def interviews_today_count(db: Session) -> int:
    start = _china_today_start_utc_naive()
    return (
        db.query(EvaluationResult)
        .filter(EvaluationResult.created_at >= start)
        .count()
    )


def interviews_by_type_today(db: Session) -> dict[str, int]:
    start = _china_today_start_utc_naive()
    rows = (
        db.query(EvaluationResult.interview_type, func.count(EvaluationResult.id))
        .filter(EvaluationResult.created_at >= start)
        .group_by(EvaluationResult.interview_type)
        .all()
    )
    out = {"video": 0, "text": 0}
    for t, c in rows:
        key = "text" if (t or "").strip().lower() == "text" else "video"
        out[key] += int(c)
    return out


def daily_stats(db: Session, days: int) -> tuple[list[dict], list[dict]]:
    """Returns (dau_by_day, interviews_by_day) using UTC date keys YYYY-MM-DD."""
    days = min(max(days, 1), 90)
    from datetime import timedelta

    today = datetime.utcnow().date()
    start = today - timedelta(days=days - 1)
    dau_rows = (
        db.query(UserActivityDay.activity_date, func.count(UserActivityDay.user_id_fk))
        .filter(UserActivityDay.activity_date >= start)
        .group_by(UserActivityDay.activity_date)
        .order_by(UserActivityDay.activity_date.asc())
        .all()
    )
    dau_map = {r[0]: int(r[1]) for r in dau_rows}
    day_col = cast(EvaluationResult.created_at, SA_Date)
    iv_rows = (
        db.query(day_col, func.count(EvaluationResult.id))
        .filter(day_col >= start)
        .group_by(day_col)
        .all()
    )
    iv_map = {}
    for d, c in iv_rows:
        if d is None:
            continue
        key = d.isoformat() if hasattr(d, "isoformat") else str(d)
        iv_map[key] = int(c)
    dau_list = []
    iv_list = []
    for i in range(days):
        d = start + timedelta(days=i)
        ds = d.isoformat()
        dau_list.append({"date": ds, "dau": dau_map.get(d, 0)})
        iv_list.append({"date": ds, "interviews": iv_map.get(ds, 0)})
    return dau_list, iv_list
