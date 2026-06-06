from __future__ import annotations

import json
import threading
from datetime import datetime
import time

from flask import Blueprint, jsonify, request
from sqlalchemy import desc, func, select
from sqlalchemy.sql import and_

from ...core.auth import get_current_user_id, require_auth
from ...db.models import (
    PracticeAnswer,
    PracticeBankQuestion,
    PracticeQuestion,
    PracticeSession,
    PracticeUserBankProgress,
    SkillProfile,
)
from ...db.session import get_db
from ...providers.llm.siliconflow import SiliconFlowClient
from ...providers.llm.chunfeng import ChunfengClient
from ...services.rag.retriever import RagRetriever

bp = Blueprint("practice", __name__)

# report background generation (in-process best-effort)
_training_report_jobs_lock = threading.Lock()
_training_report_jobs: set[int] = set()


JOB_CATEGORIES = {
    "后端": ["Java", "Python", "Go", "数据库", "Redis", "消息队列", "系统设计"],
    "前端": ["JavaScript", "Vue", "React", "工程化", "浏览器", "网络"],
    "Java": ["Java 基础", "JVM", "并发", "Spring", "MySQL", "Redis"],
    "C++": ["语言基础", "STL", "内存管理", "操作系统", "网络"],
    "Python": ["语言基础", "Web", "并发", "数据分析", "算法"],
    "Go": ["语言基础", "协程", "并发", "Gin", "MySQL", "Redis"],
    # 专项训练（对应 practice_bank_questions.category）
    "Spring Boot": ["IoC/AOP", "事务", "Spring MVC", "自动装配"],
    "MySQL": ["索引", "事务隔离", "锁/死锁", "优化"],
    "Redis": ["持久化", "主从/哨兵/集群", "缓存问题", "分布式锁"],
    "操作系统": ["进程/线程", "内存管理", "文件系统", "死锁"],
    "计算机网络": ["TCP/IP", "HTTP/HTTPS", "DNS", "TLS"],
    "系统设计": ["高并发", "缓存", "消息队列", "一致性"],
    "算法": ["基础", "双指针/二分", "树/图", "DP/贪心"],
}


def _parse_json(raw: str, default):
    try:
        return json.loads(raw or "")
    except Exception:
        return default


def _safe_letter(v: str) -> str:
    t = (v or "").strip().upper()
    return t[:1] if t else ""


TRAINING_CATEGORIES = {
    "Java",
    "Spring Boot",
    "MySQL",
    "Redis",
    "操作系统",
    "计算机网络",
    "系统设计",
    "算法",
    "Python",
    "Go",
}


def _random_order_fn(db):
    dialect = ""
    try:
        dialect = str(db.get_bind().dialect.name or "").lower()
    except Exception:
        dialect = ""
    return func.random() if "sqlite" in dialect else func.rand()


def _pick_bank_questions(db, *, user_id: int, job_name: str, count: int) -> list[PracticeBankQuestion]:
    # 按专项筛选（practice_bank_questions.category）
    job = job_name.strip()

    # 非专项训练类：保持原来的随机抽取逻辑
    if job not in TRAINING_CATEGORIES and job not in ("算法岗", "算法工程师"):
        q = db.query(PracticeBankQuestion)
        # 过滤：必须有有效四选项与答案，否则前端会出现“没有选项”
        q = q.filter(PracticeBankQuestion.generation_status == "ready")
        q = q.filter(PracticeBankQuestion.options_json != "[]")
        q = q.filter(PracticeBankQuestion.correct_answer != "")
        rows = q.order_by(_random_order_fn(db)).limit(count).all()
        return list(rows)

    if job in ("算法岗", "算法工程师"):
        job = "算法"

    # 专项训练入口：必须从 source_name=专项训练 的题库抽题
    # 否则会混入 notes 题库，导致 _is_training_session() 认为不是专项训练，从而不触发“建议生成&缓存”
    base_q = (
        db.query(PracticeBankQuestion)
        .filter(PracticeBankQuestion.category == job)
        .filter(PracticeBankQuestion.source_name == "专项训练")
    )
    # 过滤：必须有有效四选项与答案，否则前端会出现“没有选项”
    base_q = base_q.filter(PracticeBankQuestion.generation_status == "ready")
    base_q = base_q.filter(PracticeBankQuestion.options_json != "[]")
    base_q = base_q.filter(PracticeBankQuestion.correct_answer != "")

    order_fn = _random_order_fn(db)
    chosen: list[PracticeBankQuestion] = []
    chosen_ids: set[int] = set()

    # 1) 错题必出：wrong_pending=1 的题，优先出题直到做对一次移出
    wrong_rows = (
        db.query(PracticeBankQuestion)
        .join(
            PracticeUserBankProgress,
            and_(
                PracticeUserBankProgress.bank_question_id_fk == PracticeBankQuestion.id,
                PracticeUserBankProgress.user_id_fk == user_id,
                PracticeUserBankProgress.category == job,
                PracticeUserBankProgress.wrong_pending.is_(True),
            ),
        )
        .filter(
            PracticeBankQuestion.generation_status == "ready",
            PracticeBankQuestion.options_json != "[]",
            PracticeBankQuestion.correct_answer != "",
        )
        .order_by(order_fn)
        .limit(count)
        .all()
    )
    for row in wrong_rows:
        if row.id not in chosen_ids:
            chosen.append(row)
            chosen_ids.add(row.id)
        if len(chosen) >= count:
            return chosen

    remaining = count - len(chosen)

    # 2) 未做过优先：progress 表中没有记录的题
    seen_subq = (
        db.query(PracticeUserBankProgress.bank_question_id_fk)
        .filter(PracticeUserBankProgress.user_id_fk == user_id, PracticeUserBankProgress.category == job)
        .subquery()
    )
    unseen_q = base_q.filter(~PracticeBankQuestion.id.in_(seen_subq))
    if chosen_ids:
        unseen_q = unseen_q.filter(~PracticeBankQuestion.id.in_(list(chosen_ids)))
    unseen_rows = unseen_q.order_by(order_fn).limit(remaining).all()
    for row in unseen_rows:
        if row.id not in chosen_ids:
            chosen.append(row)
            chosen_ids.add(row.id)
        if len(chosen) >= count:
            return chosen

    remaining = count - len(chosen)

    # 3) 都做过一轮后：从已做对（wrong_pending=0）的题随机抽补齐
    known_ok_rows = (
        db.query(PracticeBankQuestion)
        .join(
            PracticeUserBankProgress,
            and_(
                PracticeUserBankProgress.bank_question_id_fk == PracticeBankQuestion.id,
                PracticeUserBankProgress.user_id_fk == user_id,
                PracticeUserBankProgress.category == job,
                PracticeUserBankProgress.wrong_pending.is_(False),
            ),
        )
        .filter(
            PracticeBankQuestion.generation_status == "ready",
            PracticeBankQuestion.options_json != "[]",
            PracticeBankQuestion.correct_answer != "",
        )
    )
    if chosen_ids:
        known_ok_rows = known_ok_rows.filter(~PracticeBankQuestion.id.in_(list(chosen_ids)))
    rows = known_ok_rows.order_by(order_fn).limit(remaining).all()
    for row in rows:
        if row.id not in chosen_ids:
            chosen.append(row)
            chosen_ids.add(row.id)
        if len(chosen) >= count:
            return chosen

    remaining = count - len(chosen)
    if remaining <= 0:
        return chosen

    # 4) 兜底：若仍不足（例如 progress 数据缺失/过滤导致），直接从本专项题库随机补齐
    fill_q = base_q
    if chosen_ids:
        fill_q = fill_q.filter(~PracticeBankQuestion.id.in_(list(chosen_ids)))
    fill_rows = fill_q.order_by(order_fn).limit(remaining).all()
    for row in fill_rows:
        if row.id not in chosen_ids:
            chosen.append(row)
            chosen_ids.add(row.id)
        if len(chosen) >= count:
            return chosen

    return chosen


def _build_training_advice(*, job_name: str, wrong_questions: list[dict], accuracy: int, total: int) -> str:
    if total <= 0:
        return "建议：开始做一轮专项训练，先把题刷完再复盘错题。"
    if not wrong_questions:
        return f"建议：本轮全对（{accuracy}%）。下一轮继续随机抽题巩固；如果想更稳，建议把本专项再刷 1 轮并快速复盘解析。"

    # 按知识点（这里用 category 字段）聚合错题
    by_cat: dict[str, int] = {}
    for item in wrong_questions:
        c = (item.get("category") or "").strip() or "未分类"
        by_cat[c] = by_cat.get(c, 0) + 1
    top = sorted(by_cat.items(), key=lambda x: x[1], reverse=True)[:3]
    top_str = "、".join([f"{k}({v})" for k, v in top])
    wrong_n = len(wrong_questions)

    lines = [
        f"建议：本轮错题 {wrong_n}/{total}（正确率 {accuracy}%）。优先把错题对应知识点吃透后再开下一轮。",
        f"1) 先复盘：重点知识点 {top_str}，把每个知识点的错因写成 1 句话（概念不清/条件没读全/选项干扰）。",
        "2) 再巩固：立刻重做本轮错题（系统会在下一轮优先出你做错的题，直到做对一次）。",
        f"3) 再扩展：在「{job_name}」专项里继续随机抽 5-10 题，确保把刚复盘的知识点覆盖到。",
    ]
    return "\n".join(lines).strip()


def _is_training_session(db, session_id: int) -> bool:
    # 判断该 session 是否包含 source_name=专项训练 的题
    row = (
        db.query(PracticeQuestion.id)
        .join(PracticeBankQuestion, PracticeBankQuestion.id == PracticeQuestion.bank_question_id_fk)
        .filter(PracticeQuestion.session_id_fk == session_id, PracticeBankQuestion.source_name == "专项训练")
        .first()
    )
    return bool(row)


def _compute_session_report(db, *, s: PracticeSession) -> tuple[dict, list[dict]]:
    """
    返回 (session_metrics, wrong_questions)
    统一口径：
    - 题量 total_questions = 本场实际题目数（practice_questions）
    - answered = 实际已作答数（practice_answers）
    - correct = 实际答对数（practice_answers.is_correct）
    - accuracy = correct / total_questions（而不是 correct / answered）
    """
    total_questions = (
        db.query(func.count(PracticeQuestion.id))
        .filter(PracticeQuestion.session_id_fk == s.id)
        .scalar()
        or 0
    )
    answers = db.query(PracticeAnswer).filter(PracticeAnswer.session_id_fk == s.id).all()
    answered = len(answers)
    correct = sum(1 for a in answers if bool(a.is_correct))
    accuracy = int(round((correct / max(int(total_questions), 1)) * 100)) if total_questions else 0

    wrong_question_ids = [a.question_id_fk for a in answers if not bool(a.is_correct)]
    wrong: list[dict] = []
    if wrong_question_ids:
        qs = (
            db.query(PracticeQuestion)
            .filter(PracticeQuestion.session_id_fk == s.id, PracticeQuestion.id.in_(wrong_question_ids))
            .order_by(PracticeQuestion.order_no.asc())
            .all()
        )
        ans_map = {a.question_id_fk: a for a in answers}
        for q in qs:
            a = ans_map.get(q.id)
            wrong.append(
                {
                    "order_no": q.order_no,
                    "stem": q.stem,
                    "user_answer": (a.user_answer if a else ""),
                    "correct_answer": q.correct_answer,
                    "explanation": q.explanation or "",
                    # 详细解析：优先用 PracticeAnswer.analysis（含大模型补充解析）
                    "analysis": (a.analysis if a and getattr(a, "analysis", None) else ""),
                    "category": q.category or "",
                }
            )

    metrics = {
        "id": s.id,
        "job_name": s.job_name,
        "status": s.status,
        "total_questions": int(total_questions),
        "answered": int(answered),
        "correct": int(correct),
        "accuracy": int(accuracy),
        "created_at": s.created_at.isoformat() if s.created_at else None,
        "completed_at": s.completed_at.isoformat() if s.completed_at else None,
    }
    return metrics, wrong


def _generate_deepseek_advice(
    *, job_name: str, metrics: dict, wrong_questions: list[dict]
) -> tuple[str, str, list[dict]]:
    """
    返回 (advice, model, sources)。失败则返回规则版 advice。
    """
    # 规则版兜底
    fallback = _build_training_advice(
        job_name=job_name,
        wrong_questions=wrong_questions,
        accuracy=int(metrics.get("accuracy") or 0),
        total=int(metrics.get("total_questions") or 0),
    )
    try:
        # 按需求：专项训练建议不做 RAG，仅调用 Chunfeng 的 GPT-5.4
        sources: list[dict] = []
        llm = ChunfengClient()
        wrong_brief = []
        for w in wrong_questions[:12]:
            wrong_brief.append(
                {
                    "order_no": w.get("order_no"),
                    "category": w.get("category"),
                    "stem": (w.get("stem") or "")[:200],
                    "user_answer": w.get("user_answer"),
                    "correct_answer": w.get("correct_answer"),
                }
            )
        prompt = (
            "你是严格但很会带练的面试教练。请基于这次专项训练结果，输出“非常具体、可执行”的复盘与下一步训练计划。\n"
            "要求：\n"
            "1) 用 4-8 条要点输出（信息密度高，但不要长篇大论）\n"
            "2) 每条都要包含可执行动作：做什么 + 做多少 + 顺序/时间（例如：先重做错题 1 轮；再按知识点各刷 10 题；最后做 1 次混合测）\n"
            "3) 必须结合错题的知识点(category)给出针对性纠错方案：常见误区 -> 如何自测 -> 训练题型建议\n"
            "4) 输出必须包含一个“下一轮训练清单”（按天/按 30-60 分钟/按题量都可以），并给出验收标准（例如：正确率、错题清零等）\n"
            "5) 不要输出JSON，只输出中文纯文本。\n\n"
            f"【专项】{job_name}\n"
            f"【本次统计】题量={metrics.get('total_questions')}，答题={metrics.get('answered')}，答对={metrics.get('correct')}，正确率={metrics.get('accuracy')}%\n"
            f"【错题摘要】{wrong_brief}\n"
        )
        reply = llm.chat(
            messages=[
                {"role": "system", "content": "你输出的建议必须具体到步骤和数量，避免空泛。"},
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
            model="gpt-5.4",
        )
        advice = (reply.content or "").strip()
        if not advice:
            return fallback, "", sources
        return advice, (reply.model or ""), sources
    except Exception:
        return fallback, "", []


def _make_analysis_with_llm(
    *,
    llm: SiliconFlowClient,
    rag: RagRetriever | None,
    bank: PracticeBankQuestion | None,
    q: PracticeQuestion,
    user_answer: str,
    is_correct: bool,
) -> tuple[str, list[dict], str]:
    """
    Return (analysis_text, sources, model).
    Falls back to local explanation only if LLM/RAG unavailable.
    """
    correct = (q.correct_answer or "").upper()
    base = (
        f"你的答案：{user_answer}；正确答案：{correct}。\n"
        f"结果：{'正确' if is_correct else '错误'}。\n"
    )
    local_expl = (q.explanation or "").strip()
    if not local_expl and bank is not None:
        local_expl = (bank.explanation or "").strip()
    if local_expl:
        base += f"\n【题库解析】\n{local_expl}\n"

    # If bank has cached LLM explanation, reuse it.
    cached_llm = (getattr(bank, "llm_explanation", "") or "").strip() if bank is not None else ""
    if cached_llm:
        base += f"\n【大模型补充解析】\n{cached_llm}\n"
        cached_model = (getattr(bank, "llm_model", "") or "").strip()
        return base.strip(), [], cached_model

    sources: list[dict] = []
    context = ""
    used_kb = False
    if rag is not None:
        try:
            query_text = (bank.title if bank and bank.title else q.stem)[:200]
            chunks = rag.query(query_text)
            if chunks:
                used_kb = True
                sources = [{"source": c.source, "snippet": c.content[:200]} for c in chunks]
                context = "\n\n".join([c.content for c in chunks])
        except Exception:
            sources = []
            context = ""
            used_kb = False

    # LLM enhancement (DeepSeek-R1)
    try:
        stem = (bank.stem_md if bank and bank.stem_md else q.stem) or ""
        sol = (bank.solution_md if bank and bank.solution_md else "") or ""
        opts = _parse_json(q.options_json, [])
        opts_text = "\n".join([str(x) for x in opts]) if opts else ""
        kb_tip = "已命中知识库片段，请优先依据片段与题库解析补充讲解。" if used_kb else "未命中知识库片段，请基于题库解析与通用知识讲解。"
        prompt = (
            "请给出这道单选题的高质量解析，要求：\n"
            "1) 先用1句话点出考点\n"
            "2) 解释正确选项为什么对（尽量结合关键原理/步骤）\n"
            "3) 简要指出至少2个干扰项为什么错（常见误区）\n"
            "4) 给出1条记忆/解题技巧\n"
            "输出为可读文本即可，不要输出JSON。\n\n"
            f"{kb_tip}\n\n"
            f"【题目】\n{stem}\n\n"
            f"【选项】\n{opts_text}\n\n"
            f"【正确答案】{correct}\n"
            f"【用户选择】{user_answer}\n\n"
            f"【题库解题思路/参考答案】\n{sol}\n\n"
            + (f"【知识库片段】\n{context}\n\n" if used_kb and context else "")
        )
        reply = llm.chat(
            messages=[
                {
                    "role": "system",
                    "content": "你是严谨的算法面试讲解老师，输出清晰、短小但信息密度高的解析。",
                },
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
            model="deepseek-ai/DeepSeek-R1",
        )
        extra = (reply.content or "").strip()
        if extra:
            base += f"\n【大模型补充解析】\n{extra}\n"
        return base.strip(), sources, reply.model
    except Exception:
        # fallback: local only
        return base.strip(), sources, ""


def _update_skill_profile(db, user_id: int, dimension: str, is_correct: bool) -> None:
    row = (
        db.query(SkillProfile)
        .filter(SkillProfile.user_id_fk == user_id, SkillProfile.dimension == dimension)
        .one_or_none()
    )
    if row is None:
        row = SkillProfile(user_id_fk=user_id, dimension=dimension, total_answered=0, correct_answered=0, accuracy=0)
        db.add(row)
    row.total_answered = int(row.total_answered or 0) + 1
    if is_correct:
        row.correct_answered = int(row.correct_answered or 0) + 1
    row.accuracy = int(round((row.correct_answered / max(row.total_answered, 1)) * 100))
    row.last_updated = datetime.utcnow()


@bp.get("/practice/jobs")
def list_jobs():
    # 前端专项练习页按 name 匹配卡片，这里把专项作为一级 job 返回，方便直接映射。
    jobs = []
    for name in (
        "Java",
        "Spring Boot",
        "MySQL",
        "Redis",
        "操作系统",
        "计算机网络",
        "系统设计",
        "算法",
        "Python",
        "Go",
    ):
        jobs.append({"name": name, "children": JOB_CATEGORIES.get(name, [])})
    return jsonify({"jobs": jobs})


@bp.post("/practice/sessions")
@require_auth
def create_session():
    payload = request.get_json(silent=True) or {}
    job_name = str(payload.get("job_name") or "后端").strip() or "后端"
    count = min(max(int(payload.get("count") or 5), 3), 20)

    db = get_db()
    uid = int(get_current_user_id())

    s = PracticeSession(user_id_fk=uid, job_name=job_name, total_questions=count, current_index=0, correct_count=0)
    db.add(s)
    db.flush()

    bank_questions = _pick_bank_questions(db, user_id=uid, job_name=job_name, count=count)
    if len(bank_questions) < count:
        return (
            jsonify(
                {
                    "error": "not enough valid mcq questions in bank",
                    "hint": "请先运行修复脚本生成四选项：python scripts/repair_practice_bank_mcq.py",
                    "available": len(bank_questions),
                    "needed": count,
                }
            ),
            400,
        )

    for i, bq in enumerate(bank_questions, start=1):
        db.add(
            PracticeQuestion(
                session_id_fk=s.id,
                bank_question_id_fk=bq.id,
                order_no=i,
                stem=bq.stem_md or bq.title,
                options_json=bq.options_json or "[]",
                correct_answer=(bq.correct_answer or "A").upper(),
                explanation=bq.explanation or "",
                category=bq.category or "算法",
            )
        )
    db.commit()

    return jsonify({"session_id": s.id, "job_name": s.job_name, "total_questions": s.total_questions})


@bp.get("/practice/sessions/<int:session_id>")
@require_auth
def get_session(session_id: int):
    db = get_db()
    uid = int(get_current_user_id())

    s = db.query(PracticeSession).filter(PracticeSession.id == session_id, PracticeSession.user_id_fk == uid).one_or_none()
    if s is None:
        return jsonify({"error": "session not found"}), 404

    questions = (
        db.query(PracticeQuestion)
        .filter(PracticeQuestion.session_id_fk == s.id)
        .order_by(PracticeQuestion.order_no.asc(), PracticeQuestion.id.asc())
        .all()
    )

    answers = {
        a.question_id_fk: a
        for a in db.query(PracticeAnswer).filter(PracticeAnswer.session_id_fk == s.id).all()
    }

    return jsonify(
        {
            "session": {
                "id": s.id,
                "job_name": s.job_name,
                "status": s.status,
                "total_questions": s.total_questions,
                "current_index": s.current_index,
                "correct_count": s.correct_count,
                "created_at": s.created_at.isoformat() if s.created_at else None,
            },
            "questions": [
                {
                    "id": q.id,
                    "order_no": q.order_no,
                    "stem": q.stem,
                    "options": _parse_json(q.options_json, []),
                    "category": q.category,
                    "user_answer": (answers[q.id].user_answer if q.id in answers else ""),
                    "is_correct": (bool(answers[q.id].is_correct) if q.id in answers else None),
                    "analysis": (answers[q.id].analysis if q.id in answers else ""),
                    "correct_answer": q.correct_answer if q.id in answers else "",
                }
                for q in questions
            ],
        }
    )


@bp.post("/practice/sessions/<int:session_id>/answer")
@require_auth
def submit_answer(session_id: int):
    payload = request.get_json(silent=True) or {}
    question_id = int(payload.get("question_id") or 0)
    user_answer = _safe_letter(str(payload.get("user_answer") or ""))

    if question_id <= 0 or user_answer not in ("A", "B", "C", "D"):
        return jsonify({"error": "invalid payload"}), 400

    db = get_db()
    uid = int(get_current_user_id())

    s = db.query(PracticeSession).filter(PracticeSession.id == session_id, PracticeSession.user_id_fk == uid).one_or_none()
    if s is None:
        return jsonify({"error": "session not found"}), 404

    q = db.query(PracticeQuestion).filter(PracticeQuestion.id == question_id, PracticeQuestion.session_id_fk == s.id).one_or_none()
    if q is None:
        return jsonify({"error": "question not found"}), 404

    existing = (
        db.query(PracticeAnswer)
        .filter(PracticeAnswer.session_id_fk == s.id, PracticeAnswer.question_id_fk == q.id)
        .one_or_none()
    )
    if existing is not None:
        return jsonify({"error": "question already answered"}), 400

    is_correct = user_answer == (q.correct_answer or "").upper()
    bank = None
    if q.bank_question_id_fk:
        bank = db.query(PracticeBankQuestion).filter(PracticeBankQuestion.id == q.bank_question_id_fk).one_or_none()

    # 专项训练：题库解析 + 大模型补充（不走 RAG，且缓存到题库避免重复付费）
    if bank is not None and (bank.source_name or "") == "专项训练":
        base_expl = (q.explanation or bank.explanation or "建议复习该知识点。").strip()
        analysis = (
            f"你的答案：{user_answer}；正确答案：{q.correct_answer}。\n"
            f"结果：{'正确' if is_correct else '错误'}。\n\n"
            f"【题库解析】\n{base_expl}\n"
        ).strip()
        sources = []

        cached_llm = (getattr(bank, "llm_explanation", "") or "").strip()
        if cached_llm:
            analysis = (analysis + "\n\n【大模型补充解析】\n" + cached_llm).strip()
            llm_model = (getattr(bank, "llm_model", "") or "").strip()
        else:
            llm_model = ""
            try:
                llm = SiliconFlowClient()
                opts = _parse_json(q.options_json, [])
                opts_text = "\n".join([str(x) for x in opts]) if opts else ""
                prompt = (
                    "请基于【题库解析】对这道单选题做补充讲解，要求：\n"
                    "1) 1句话点明考点\n"
                    "2) 解释正确选项为什么对\n"
                    "3) 简要指出至少2个错误选项的误区\n"
                    "4) 用不超过120字，总结成易记的要点\n"
                    "只输出可读文本，不要输出JSON。\n\n"
                    f"【题目】\n{q.stem}\n\n"
                    f"【选项】\n{opts_text}\n\n"
                    f"【正确答案】{q.correct_answer}\n"
                    f"【题库解析】\n{base_expl}\n"
                )
                reply = llm.chat(
                    messages=[
                        {"role": "system", "content": "你是严谨的面试讲解老师，输出简洁、结构清晰的解析。"},
                        {"role": "user", "content": prompt},
                    ],
                    temperature=0.2,
                    model="deepseek-ai/DeepSeek-R1",
                )
                extra = (reply.content or "").strip()
                llm_model = reply.model
                if extra:
                    analysis = (analysis + "\n\n【大模型补充解析】\n" + extra).strip()
                    bank.llm_explanation = extra
                    bank.llm_model = llm_model
                    bank.llm_generated_at = datetime.utcnow()
            except Exception:
                llm_model = ""
                analysis = (analysis + "\n\n【大模型补充解析】\n（大模型暂不可用，仅展示题库解析）").strip()
    else:
        # Enhance analysis with RAG + DeepSeek-R1 (best-effort)
        llm_model = ""
        sources = []
        try:
            llm = SiliconFlowClient()
            rag = RagRetriever()
            analysis, sources, llm_model = _make_analysis_with_llm(
                llm=llm,
                rag=rag,
                bank=bank,
                q=q,
                user_answer=user_answer,
                is_correct=is_correct,
            )
            # Cache LLM part into bank to avoid repeated calls next time.
            if bank is not None and llm_model and not (bank.llm_explanation or "").strip():
                # extract only the extra section if present; otherwise store whole analysis without user-specific lines
                extra = ""
                marker = "【大模型补充解析】"
                if marker in analysis:
                    extra = analysis.split(marker, 1)[1].strip()
                if extra:
                    bank.llm_explanation = extra
                    bank.llm_model = llm_model
                    bank.llm_generated_at = datetime.utcnow()
        except Exception:
            analysis = (
                f"你的答案：{user_answer}；正确答案：{q.correct_answer}。\n"
                f"解析：{q.explanation or (bank.explanation if bank else '') or '建议复习该知识点。'}"
            )

    db.add(
        PracticeAnswer(
            session_id_fk=s.id,
            question_id_fk=q.id,
            user_answer=user_answer,
            is_correct=is_correct,
            analysis=analysis,
        )
    )

    # 更新专项训练进度（用于下次抽题：错题必出直到做对一次）
    if bank is not None and q.bank_question_id_fk:
        try:
            category = (bank.category or q.category or s.job_name or "").strip()
            prog = (
                db.query(PracticeUserBankProgress)
                .filter(
                    PracticeUserBankProgress.user_id_fk == uid,
                    PracticeUserBankProgress.bank_question_id_fk == int(q.bank_question_id_fk),
                )
                .one_or_none()
            )
            if prog is None:
                prog = PracticeUserBankProgress(
                    user_id_fk=uid,
                    bank_question_id_fk=int(q.bank_question_id_fk),
                    category=category,
                    wrong_pending=False,
                    last_is_correct=False,
                    wrong_count=0,
                    correct_count=0,
                )
                db.add(prog)
            prog.category = category
            prog.last_answered_at = datetime.utcnow()
            prog.last_is_correct = bool(is_correct)
            if is_correct:
                prog.correct_count = int(prog.correct_count or 0) + 1
                prog.wrong_pending = False
            else:
                prog.wrong_count = int(prog.wrong_count or 0) + 1
                prog.wrong_pending = True
        except Exception:
            # best-effort，不影响主流程
            pass

    s.current_index = int(s.current_index or 0) + 1
    if is_correct:
        s.correct_count = int(s.correct_count or 0) + 1

    _update_skill_profile(db, uid, q.category or "基础", is_correct)

    if s.current_index >= int(s.total_questions or 0):
        s.status = "completed"
        s.completed_at = datetime.utcnow()

    db.commit()

    # 专项训练：完成时异步生成一次 DeepSeek 深度建议并缓存（不影响本次响应速度）
    if s.status == "completed":
        try:
            if _is_training_session(db, s.id):
                has_cached = bool((getattr(s, "training_report_json", "") or "").strip()) and bool(
                    (getattr(s, "training_advice_generated_at", None))
                )
                if not has_cached:
                    with _training_report_jobs_lock:
                        if s.id not in _training_report_jobs:
                            _training_report_jobs.add(s.id)
                            session_id2 = int(s.id)
                            job_name2 = str(s.job_name or "").strip()
                            # 用 DB 字段标记“生成中”，避免 debug/reloader 多进程导致内存状态不同步
                            try:
                                # 带上开始时间，便于 report 接口做超时兜底
                                s.training_advice_model = f"__generating__@{int(time.time())}"
                                db.commit()
                            except Exception:
                                pass

                            def _run():
                                from ...db.session import create_script_session

                                try:
                                    db2 = create_script_session()
                                    try:
                                        s2 = db2.query(PracticeSession).filter(PracticeSession.id == session_id2).one_or_none()
                                        if s2 is None:
                                            return
                                        has_cached2 = bool((getattr(s2, "training_report_json", "") or "").strip()) and bool(
                                            (getattr(s2, "training_advice_generated_at", None))
                                        )
                                        if has_cached2:
                                            return
                                        metrics2, wrong2 = _compute_session_report(db2, s=s2)
                                        advice2, model2, sources2 = _generate_deepseek_advice(
                                            job_name=job_name2, metrics=metrics2, wrong_questions=wrong2
                                        )
                                        s2.training_report_json = json.dumps(
                                            {"session": metrics2, "wrong_questions": wrong2, "advice_sources": sources2},
                                            ensure_ascii=False,
                                        )
                                        s2.training_advice = advice2
                                        s2.training_advice_model = (model2 or "").strip() or "__ok__"
                                        s2.training_advice_generated_at = datetime.utcnow()
                                        db2.commit()
                                    except Exception as e:
                                        # 失败也要落库：避免前端一直“生成中”
                                        try:
                                            metrics2, wrong2 = _compute_session_report(db2, s=s2) if "s2" in locals() and s2 else ({}, [])
                                            fallback2 = _build_training_advice(
                                                job_name=job_name2,
                                                wrong_questions=wrong2,
                                                accuracy=int(metrics2.get("accuracy") or 0),
                                                total=int(metrics2.get("total_questions") or 0),
                                            )
                                            if "s2" in locals() and s2:
                                                if not (getattr(s2, "training_report_json", "") or "").strip():
                                                    s2.training_report_json = json.dumps(
                                                        {"session": metrics2, "wrong_questions": wrong2, "advice_sources": []},
                                                        ensure_ascii=False,
                                                    )
                                                s2.training_advice = (fallback2 + f"\n\n（DeepSeek 建议生成失败：{type(e).__name__}）").strip()
                                                s2.training_advice_model = "__failed__"
                                                s2.training_advice_generated_at = datetime.utcnow()
                                                db2.commit()
                                        except Exception:
                                            pass
                                    finally:
                                        db2.close()
                                finally:
                                    with _training_report_jobs_lock:
                                        _training_report_jobs.discard(session_id2)

                            threading.Thread(target=_run, daemon=True).start()
        except Exception:
            pass

    return jsonify(
        {
            "ok": True,
            "is_correct": is_correct,
            "correct_answer": q.correct_answer,
            "analysis": analysis,
            "sources": sources,
            "model": llm_model,
            "session_status": s.status,
            "progress": {
                "current": s.current_index,
                "total": s.total_questions,
                "correct": s.correct_count,
            },
        }
    )


@bp.get("/practice/sessions/<int:session_id>/report")
@require_auth
def report(session_id: int):
    db = get_db()
    uid = int(get_current_user_id())

    s = db.query(PracticeSession).filter(PracticeSession.id == session_id, PracticeSession.user_id_fk == uid).one_or_none()
    if s is None:
        return jsonify({"error": "session not found"}), 404

    # 专项训练：优先读取缓存的“完整版练习报告”（只生成一次）
    cached = (getattr(s, "training_report_json", "") or "").strip()
    cached_advice = (getattr(s, "training_advice", "") or "").strip()
    if cached:
        data = _parse_json(cached, {})
        sess = data.get("session") or {}
        wrong = data.get("wrong_questions") or []
        advice_sources = data.get("advice_sources") or []
        return jsonify(
            {
                "session": sess,
                "advice": cached_advice or "-",
                "wrong_questions": wrong,
                "advice_sources": advice_sources,
                "generating": False,
            }
        )

    # 未缓存：统一用同一套口径计算
    metrics, wrong = _compute_session_report(db, s=s)
    advice_text = _build_training_advice(
        job_name=s.job_name,
        wrong_questions=wrong,
        accuracy=int(metrics.get("accuracy") or 0),
        total=int(metrics.get("total_questions") or 0),
    )

    # 仅用于“刚完成的一次训练”：如果完成时已启动后台 DeepSeek 生成，则返回 generating=true 供前端轮询。
    generating = False
    if s.status == "completed" and _is_training_session(db, s.id) and not cached:
        # 以 DB 状态为准（避免多进程下内存集合不同步）
        model_flag = (getattr(s, "training_advice_model", "") or "").strip()
        if model_flag.startswith("__generating__"):
            generating = True
            # 兼容老数据：如果还是 "__generating__"（没有时间戳），先升级为带时间戳的格式，
            # 否则超时兜底无法生效，会永远卡在 generating。
            try:
                if model_flag == "__generating__":
                    s.training_advice_model = f"__generating__@{int(time.time())}"
                    db.commit()
                    model_flag = (getattr(s, "training_advice_model", "") or "").strip()
            except Exception:
                pass
            # 超时兜底：如果超过 3 分钟仍在 generating，则标记失败并回退规则建议（避免一直转圈）
            try:
                ts = None
                parts = model_flag.split("@", 1)
                if len(parts) == 2:
                    ts = int(parts[1])
                if ts and (int(time.time()) - ts) > 180:
                    advice_text = (advice_text + "\n\n（DeepSeek 建议生成超时：已回退为规则建议，可稍后再试）").strip()
                    s.training_advice = advice_text
                    s.training_advice_model = "__failed__"
                    s.training_advice_generated_at = datetime.utcnow()
                    # 让下次打开直接读缓存，不再 generating
                    if not (getattr(s, "training_report_json", "") or "").strip():
                        s.training_report_json = json.dumps(
                            {"session": metrics, "wrong_questions": wrong, "advice_sources": []},
                            ensure_ascii=False,
                        )
                    db.commit()
                    generating = False
            except Exception:
                generating = True

    return jsonify(
        {
            "session": metrics,
            "advice": advice_text,
            "wrong_questions": wrong,
            "generating": generating,
        }
    )


@bp.get("/practice/training/sessions")
@require_auth
def list_training_sessions():
    """
    个人中心「专项训练」记录列表：
    - 只返回题库 source_name=专项训练 的 session
    - 仅本人可见
    """
    db = get_db()
    uid = int(get_current_user_id())
    page = max(int(request.args.get("page") or 1), 1)
    page_size = min(max(int(request.args.get("page_size") or 10), 1), 50)

    # 找出包含专项训练题的 session_id
    session_ids_q = (
        select(PracticeSession.id)
        .join(PracticeQuestion, PracticeQuestion.session_id_fk == PracticeSession.id)
        .join(PracticeBankQuestion, PracticeBankQuestion.id == PracticeQuestion.bank_question_id_fk)
        .filter(PracticeSession.user_id_fk == uid, PracticeBankQuestion.source_name == "专项训练")
        .distinct()
    )

    q = (
        db.query(PracticeSession)
        .filter(PracticeSession.id.in_(session_ids_q))
        .filter(PracticeSession.status == "completed")
        .order_by(desc(PracticeSession.created_at), desc(PracticeSession.id))
    )
    total = q.count()
    rows = q.offset((page - 1) * page_size).limit(page_size).all()

    items = []
    for s in rows:
        metrics, _ = _compute_session_report(db, s=s)
        items.append(
            {
                "id": s.id,
                "job_name": s.job_name,
                "status": s.status,
                "total_questions": int(metrics.get("total_questions") or 0),
                "answered": int(metrics.get("answered") or 0),
                "correct": int(metrics.get("correct") or 0),
                "accuracy": int(metrics.get("accuracy") or 0),
                "created_at": metrics.get("created_at"),
                "completed_at": metrics.get("completed_at"),
            }
        )

    return jsonify({"items": items, "total": total, "page": page, "page_size": page_size})


@bp.delete("/practice/training/sessions/<int:session_id>")
@require_auth
def delete_training_session(session_id: int):
    """
    删除个人中心「专项训练」记录：
    - 仅允许删除本人 session
    - 仅允许删除包含专项训练题（source_name=专项训练）的 session
    - 级联删除 practice_questions / practice_answers（ORM cascade）
    """
    db = get_db()
    uid = int(get_current_user_id())

    s = db.query(PracticeSession).filter(PracticeSession.id == session_id, PracticeSession.user_id_fk == uid).one_or_none()
    if s is None:
        return jsonify({"error": "session not found"}), 404

    if not _is_training_session(db, s.id):
        return jsonify({"error": "not a training session"}), 400

    db.delete(s)
    db.commit()
    return jsonify({"ok": True, "deleted_id": session_id})
