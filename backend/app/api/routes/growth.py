from __future__ import annotations

import json
import math
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone

from flask import Blueprint, jsonify, request
from sqlalchemy import case, desc, func

from ...core.auth import get_current_user_id, require_auth
from ...db.models import (
    EvaluationResult,
    InterviewSession,
    PracticeAnswer,
    PracticeQuestion,
    PracticeSession,
    SessionOwnership,
)
from ...db.session import get_db

bp = Blueprint("growth", __name__)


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


def _clamp(n: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, n))


def _safe_int(v, default: int = 0) -> int:
    try:
        return int(v)
    except Exception:
        return default


def _pct(n: float) -> int:
    if not math.isfinite(n):
        return 0
    return int(round(_clamp(n, 0, 100)))


def _stddev(values: list[float]) -> float:
    xs = [float(x) for x in values if x is not None and math.isfinite(float(x))]
    if len(xs) <= 1:
        return 0.0
    m = sum(xs) / len(xs)
    var = sum((x - m) ** 2 for x in xs) / (len(xs) - 1)
    return math.sqrt(max(0.0, var))


def _dim_pick_expression_score(dimensions: dict) -> float | None:
    """尽量从不同模型/口径里捞到“表达/语言”维度分。"""
    if not isinstance(dimensions, dict):
        return None
    for key in ("语言表达力", "表达能力", "表达交流", "表达"):
        if key in dimensions:
            try:
                return float(dimensions.get(key) or 0)
            except Exception:
                return None
    return None


@dataclass
class _Event:
    occurred_at: datetime
    payload: dict


def _date_range_utc(*, end_utc: datetime, days: int) -> list[date]:
    """
    返回 [end-days+1, ..., end]（UTC自然日）列表，用于生成趋势序列（缺口补 0/None）。
    """
    end_d = (end_utc.date() if isinstance(end_utc, datetime) else end_utc)
    start_d = end_d - timedelta(days=max(days, 1) - 1)
    out = []
    cur = start_d
    while cur <= end_d:
        out.append(cur)
        cur += timedelta(days=1)
    return out


def _series_fill(dates: list[date], mapping: dict[date, float | None]) -> list[float | None]:
    return [mapping.get(d) for d in dates]


def _practice_dimension_stats(db, *, uid: int, start: datetime, end: datetime) -> list[dict]:
    """
    真实维度统计（题目分类/知识域）：在 [start, end) 内按 PracticeQuestion.category 聚合 PracticeAnswer。
    """
    rows = (
        db.query(
            PracticeQuestion.category,
            func.count(PracticeAnswer.id).label("answered"),
            func.sum(case((PracticeAnswer.is_correct.is_(True), 1), else_=0)).label("correct"),
        )
        .join(PracticeSession, PracticeSession.id == PracticeQuestion.session_id_fk)
        .join(PracticeAnswer, PracticeAnswer.question_id_fk == PracticeQuestion.id)
        .filter(
            PracticeSession.user_id_fk == uid,
            PracticeAnswer.created_at >= start,
            PracticeAnswer.created_at < end,
        )
        .group_by(PracticeQuestion.category)
        .all()
    )
    out = []
    for cat, answered, correct in rows or []:
        a = _safe_int(answered, 0)
        c = _safe_int(correct, 0)
        out.append(
            {
                "dimension": str(cat or "未分类"),
                "answered": a,
                "correct": c,
                "accuracy": _pct((c / max(a, 1)) * 100.0),
            }
        )
    out.sort(key=lambda x: (-int(x.get("answered") or 0), str(x.get("dimension"))))
    return out


def _weighted_accuracy(stats: list[dict]) -> int:
    num = 0.0
    den = 0.0
    for s in stats or []:
        a = float(_safe_int(s.get("answered"), 0))
        acc = float(_safe_int(s.get("accuracy"), 0))
        if a <= 0:
            continue
        num += a * acc
        den += a
    return _pct(num / den) if den > 0 else 0


@bp.get("/growth/trajectory")
@require_auth
def growth_trajectory():
    """
    统一成长轨迹（近 N 天）：
    - 专项训练/刷题：practice_sessions（completed）+ 答题数/正确率/维度（PracticeQuestion.category）
    - 面试：evaluation_results（text/video）按 ownership 归属到用户
    """
    days = _safe_int(request.args.get("days") or 30, 30)
    days = int(_clamp(days, 1, 120))

    db = get_db()
    uid = int(get_current_user_id())

    now = datetime.utcnow()
    this_start = now - timedelta(days=days)
    this_end = now
    prev_start = now - timedelta(days=days * 2)
    prev_end = this_start

    events: list[_Event] = []

    # -------- Practice events (completed sessions) --------
    practice_sessions = (
        db.query(PracticeSession)
        .filter(
            PracticeSession.user_id_fk == uid,
            PracticeSession.status == "completed",
            PracticeSession.completed_at.isnot(None),
            PracticeSession.completed_at >= this_start,
        )
        .order_by(desc(PracticeSession.completed_at), desc(PracticeSession.id))
        .limit(120)
        .all()
    )
    for s in practice_sessions:
        # lightweight compute from answers (avoid reusing practice.py internals)
        answered = (
            db.query(func.count(PracticeAnswer.id))
            .filter(PracticeAnswer.session_id_fk == s.id)
            .scalar()
        )
        correct = (
            db.query(func.count(PracticeAnswer.id))
            .filter(PracticeAnswer.session_id_fk == s.id, PracticeAnswer.is_correct.is_(True))
            .scalar()
        )
        answered_i = _safe_int(answered, 0)
        correct_i = _safe_int(correct, 0)
        acc = _pct((correct_i / max(answered_i, 1)) * 100.0)

        # dimension distribution by PracticeQuestion.category
        dim_rows = (
            db.query(PracticeQuestion.category, func.count(PracticeQuestion.id))
            .filter(PracticeQuestion.session_id_fk == s.id)
            .group_by(PracticeQuestion.category)
            .all()
        )
        dim_counts = {str(cat or "未分类"): _safe_int(cnt, 0) for cat, cnt in (dim_rows or [])}

        occurred_at = s.completed_at or s.created_at
        events.append(
            _Event(
                occurred_at=occurred_at,
                payload={
                    "type": "practice",
                    "occurred_at": _utc_iso_z(occurred_at),
                    "ref_id": int(s.id),
                    "title": f"完成专项训练：{(s.job_name or '未命名专项').strip()}",
                    "tag": "专项训练",
                    "metrics": {
                        "accuracy": acc,
                        "answered": answered_i,
                        "correct": correct_i,
                        "total_questions": _safe_int(getattr(s, "total_questions", 0), 0),
                    },
                    "dimensions": dim_counts,
                },
            )
        )

    # -------- Interview events (evaluations) --------
    eval_rows = (
        db.query(EvaluationResult, InterviewSession)
        .join(InterviewSession, InterviewSession.id == EvaluationResult.session_id_fk)
        .join(SessionOwnership, SessionOwnership.session_id_fk == InterviewSession.id)
        .filter(SessionOwnership.user_id_fk == uid, EvaluationResult.created_at >= this_start)
        .order_by(EvaluationResult.created_at.desc())
        .limit(200)
        .all()
    )
    for ev, sess in eval_rows:
        occurred_at = ev.created_at or sess.created_at
        dims = _json_or_default(getattr(ev, "dimensions_json", None), {})
        itype = (getattr(ev, "interview_type", "") or "video").strip().lower()
        itype = "text" if itype == "text" else "video"
        total = _safe_int(getattr(ev, "total", 0), 0)
        duration_sec = getattr(ev, "duration_sec", None)
        duration_min = 0
        if duration_sec is not None:
            try:
                duration_min = max(1, int(round(float(duration_sec) / 60.0)))
            except Exception:
                duration_min = 0

        expr = _dim_pick_expression_score(dims)
        events.append(
            _Event(
                occurred_at=occurred_at,
                payload={
                    "type": "interview_text" if itype == "text" else "interview_video",
                    "occurred_at": _utc_iso_z(occurred_at),
                    "ref_id": str(sess.session_id),
                    "title": f"完成{('文字' if itype == 'text' else '视频')}面试：{(sess.job or '未指定岗位').strip()}",
                    "tag": "面试复盘",
                    "metrics": {
                        "score100": _pct(total),
                        "duration_min": duration_min,
                        "status": (getattr(ev, "status", "ok") or "ok").strip(),
                        "expression": _pct(float(expr)) if expr is not None else None,
                    },
                    "dimensions": dims if isinstance(dims, dict) else {},
                },
            )
        )

    # sort events
    events.sort(key=lambda e: (e.occurred_at or datetime.min), reverse=True)
    event_list = [e.payload for e in events[:300]]

    # -------- Indices / Radar / Series（全部基于真实记录，按本周期与上周期对比） --------
    this_dim_stats = _practice_dimension_stats(db, uid=uid, start=this_start, end=this_end)
    prev_dim_stats = _practice_dimension_stats(db, uid=uid, start=prev_start, end=prev_end)

    practice_mastery = _weighted_accuracy(this_dim_stats)
    prev_practice_mastery = _weighted_accuracy(prev_dim_stats)

    # 训练强度：真实值 + 指数化（指数是基于真实 counts 的映射）
    practice_answered = sum(_safe_int(s.get("answered"), 0) for s in this_dim_stats)
    practice_sessions_count = _safe_int(len(practice_sessions), 0)
    practice_intensity = _pct((practice_sessions_count * 10.0) + (practice_answered * 0.5))

    # 面试：本周期与上周期的真实综合分均值
    this_interview_scores = [float(e.get("metrics", {}).get("score100") or 0) for e in event_list if str(e.get("type", "")).startswith("interview_")]
    interview_perf = _pct(sum(this_interview_scores) / len(this_interview_scores)) if this_interview_scores else 0

    prev_interview_scores = (
        db.query(EvaluationResult.total)
        .join(InterviewSession, InterviewSession.id == EvaluationResult.session_id_fk)
        .join(SessionOwnership, SessionOwnership.session_id_fk == InterviewSession.id)
        .filter(
            SessionOwnership.user_id_fk == uid,
            EvaluationResult.created_at >= prev_start,
            EvaluationResult.created_at < prev_end,
        )
        .all()
    )
    prev_scores_vals = [float(_safe_int(x[0], 0)) for x in (prev_interview_scores or [])]
    prev_interview_perf = _pct(sum(prev_scores_vals) / len(prev_scores_vals)) if prev_scores_vals else 0

    # 表达指数：来自面试维度（真实均值）
    expr_vals = []
    for e in event_list:
        if not str(e.get("type", "")).startswith("interview_"):
            continue
        v = e.get("metrics", {}).get("expression")
        if v is None:
            continue
        try:
            expr_vals.append(float(v))
        except Exception:
            pass
    expression_index = _pct(sum(expr_vals) / len(expr_vals)) if expr_vals else 0

    # 稳定性：基于本周期面试分标准差（真实）
    stability_index = _pct(100.0 - (_stddev(this_interview_scores) * 1.25)) if this_interview_scores else 0

    indices = {
        "range_days": days,
        "practice_mastery_index": practice_mastery,
        "practice_intensity_index": practice_intensity,
        "interview_performance_index": interview_perf,
        "expression_index": expression_index,
        "stability_index": stability_index,
        "practice_sessions": practice_sessions_count,
        "practice_answered": practice_answered,
        "interview_sessions": len(this_interview_scores),
    }

    # Growth (环比变化，真实)
    def _growth_pct(cur: int, prev: int) -> float | None:
        if prev <= 0:
            return None
        return round(((cur - prev) / max(prev, 1)) * 100.0, 1)

    growth = {
        "practice_mastery_growth_pct": _growth_pct(practice_mastery, prev_practice_mastery),
        "interview_perf_growth_pct": _growth_pct(interview_perf, prev_interview_perf),
    }

    # Radar（选本周期答题数Top5维度作为轴，真实给出本/上周期 accuracy）
    top_axes = [s["dimension"] for s in this_dim_stats[:5]]
    if len(top_axes) < 5:
        # 若本周期不足5个维度，按上周期补齐（仍真实维度名）
        for s in prev_dim_stats:
            dname = s.get("dimension")
            if dname and dname not in top_axes:
                top_axes.append(dname)
            if len(top_axes) >= 5:
                break
    top_axes = (top_axes + ["未分类"] * 5)[:5]

    this_map = {s["dimension"]: int(s.get("accuracy") or 0) for s in this_dim_stats}
    prev_map = {s["dimension"]: int(s.get("accuracy") or 0) for s in prev_dim_stats}
    radar = {
        "axes": top_axes,
        "this_cycle": [int(this_map.get(a, 0) or 0) for a in top_axes],
        "prev_cycle": [int(prev_map.get(a, 0) or 0) for a in top_axes],
        "this_window": {"start": _utc_iso_z(this_start), "end": _utc_iso_z(this_end)},
        "prev_window": {"start": _utc_iso_z(prev_start), "end": _utc_iso_z(prev_end)},
    }

    # Trend series（按天，真实）
    # 训练：按 Answer.created_at 聚合（正确/作答）
    practice_daily_rows = (
        db.query(
            func.date(PracticeAnswer.created_at).label("d"),
            func.count(PracticeAnswer.id).label("answered"),
            func.sum(case((PracticeAnswer.is_correct.is_(True), 1), else_=0)).label("correct"),
        )
        .join(PracticeQuestion, PracticeQuestion.id == PracticeAnswer.question_id_fk)
        .join(PracticeSession, PracticeSession.id == PracticeQuestion.session_id_fk)
        .filter(
            PracticeSession.user_id_fk == uid,
            PracticeAnswer.created_at >= this_start,
            PracticeAnswer.created_at < this_end,
        )
        .group_by(func.date(PracticeAnswer.created_at))
        .all()
    )
    practice_daily_map: dict[date, float | None] = {}
    for d, a, c in practice_daily_rows or []:
        dd = d if isinstance(d, date) else None
        if dd is None:
            continue
        aa = _safe_int(a, 0)
        cc = _safe_int(c, 0)
        practice_daily_map[dd] = float(_pct((cc / max(aa, 1)) * 100.0))

    # 面试：按 Evaluation.created_at 聚合 avg(total)
    interview_daily_rows = (
        db.query(func.date(EvaluationResult.created_at).label("d"), func.avg(EvaluationResult.total).label("avg_total"))
        .join(InterviewSession, InterviewSession.id == EvaluationResult.session_id_fk)
        .join(SessionOwnership, SessionOwnership.session_id_fk == InterviewSession.id)
        .filter(
            SessionOwnership.user_id_fk == uid,
            EvaluationResult.created_at >= this_start,
            EvaluationResult.created_at < this_end,
        )
        .group_by(func.date(EvaluationResult.created_at))
        .all()
    )
    interview_daily_map: dict[date, float | None] = {}
    for d, avg_total in interview_daily_rows or []:
        dd = d if isinstance(d, date) else None
        if dd is None:
            continue
        try:
            interview_daily_map[dd] = float(_pct(float(avg_total or 0.0)))
        except Exception:
            interview_daily_map[dd] = 0.0

    date_list = _date_range_utc(end_utc=this_end, days=days)
    series = {
        "dates": [d.isoformat() for d in date_list],
        "practice_accuracy": _series_fill(date_list, practice_daily_map),
        "interview_score": _series_fill(date_list, interview_daily_map),
    }

    # -------- Milestones (lightweight rules) --------
    milestones = []

    # First ever practice / interview (all-time)
    has_practice = (
        db.query(PracticeSession.id)
        .filter(PracticeSession.user_id_fk == uid, PracticeSession.status == "completed")
        .limit(1)
        .scalar()
        is not None
    )
    has_interview = (
        db.query(EvaluationResult.id)
        .join(InterviewSession, InterviewSession.id == EvaluationResult.session_id_fk)
        .join(SessionOwnership, SessionOwnership.session_id_fk == InterviewSession.id)
        .filter(SessionOwnership.user_id_fk == uid)
        .limit(1)
        .scalar()
        is not None
    )
    milestones.append(
        {
            "key": "first_practice",
            "title": "首次完成专项训练",
            "desc": "迈出刷题复盘的第一步，后续系统将基于你的维度表现持续记录成长。",
            "achieved": bool(has_practice),
        }
    )
    milestones.append(
        {
            "key": "first_interview",
            "title": "首次完成模拟面试",
            "desc": "完成一次完整面试闭环：对话-评分-维度分析-改进计划。",
            "achieved": bool(has_interview),
        }
    )

    # Breakthroughs in recent window
    if practice_sessions:
        best_acc = max((_safe_int(e.get("metrics", {}).get("accuracy"), 0) for e in event_list if e.get("type") == "practice"), default=0)
        milestones.append(
            {
                "key": "practice_acc_80",
                "title": "专项训练正确率突破 80%",
                "desc": "正确率稳定在 80%+ 是进入“可复用知识结构”的标志。",
                "achieved": bool(best_acc >= 80),
                "meta": {"best_accuracy": int(best_acc)},
            }
        )
        milestones.append(
            {
                "key": "practice_acc_90",
                "title": "专项训练正确率突破 90%",
                "desc": "达到 90%+ 后，建议用更高难度/更综合的题型检验迁移能力。",
                "achieved": bool(best_acc >= 90),
                "meta": {"best_accuracy": int(best_acc)},
            }
        )

    if this_interview_scores:
        best_score = max(this_interview_scores) if this_interview_scores else 0
        milestones.append(
            {
                "key": "interview_score_80",
                "title": "面试综合分突破 80",
                "desc": "综合表现进入“可投递”区间，下一步建议强化短板维度的稳定性。",
                "achieved": bool(best_score >= 80),
                "meta": {"best_score": _pct(best_score)},
            }
        )
        milestones.append(
            {
                "key": "interview_score_90",
                "title": "面试综合分突破 90",
                "desc": "接近优秀候选人水平，建议聚焦更难问题与表达精炼度。",
                "achieved": bool(best_score >= 90),
                "meta": {"best_score": _pct(best_score)},
            }
        )

    # Sort milestones: achieved first, then keep stable ordering by key
    milestones = sorted(milestones, key=lambda m: (not bool(m.get("achieved")), str(m.get("key"))))

    achieved_count = len([m for m in milestones if bool(m.get("achieved"))])
    milestone_progress_pct = _pct((achieved_count / max(len(milestones), 1)) * 100.0)

    # dimensions 下拉：本周期训练维度 + 面试维度 key（真实）
    dim_set: set[str] = set([s.get("dimension") for s in this_dim_stats if s.get("dimension")])
    for ev in event_list:
        dims = ev.get("dimensions")
        if isinstance(dims, dict):
            for k in dims.keys():
                kk = str(k or "").strip()
                if kk:
                    dim_set.add(kk)

    return jsonify(
        {
            "indices": indices,
            "growth": growth,
            "radar": radar,
            "series": series,
            "milestones": milestones,
            "milestone_progress": {
                "achieved": achieved_count,
                "total": len(milestones),
                "progress_pct": milestone_progress_pct,
            },
            "events": event_list,
            "dimensions": sorted(dim_set),
            "dimension_overview": this_dim_stats,
        }
    )

