from __future__ import annotations

import json

from flask import Blueprint, jsonify, request
from sqlalchemy.exc import SQLAlchemyError

import cv2
import numpy as np
import logging

from ...core.auth import get_current_user_id, require_auth
from ...db.models import EvaluationResult, InterviewMessage, InterviewSession
from ...db.session import get_db
from ...services.session_owner_service import get_or_create_owned_session

from ...services.evaluation.scoring_service import ScoringService
from ...services.evaluation.fluency_service import FluencyService
from ...services.evaluation.emotion_service import EmotionService
from ...services.evaluation.emotion_model import get_emotion_model
from ...services.evaluation.pdf_report_service import generate_evaluation_pdf

logger = logging.getLogger("emotion-model")
_emotion_unavailable_logged = False

bp = Blueprint("evaluation", __name__)

# 实质性作答：总字符数不低于该值，且非纯问候语
MIN_ANSWER_CHARS = 30
_GREETING_ONLY = frozenset({"你好", "您好", "在", "在的", "嗯", "好的", "你好啊", "您好啊", "嗨", "喂", "hi", "hello"})


def _is_substantive_answer(user_answers: list[str]) -> bool:
    """判定是否存在实质性作答（非空且非仅问候/极短内容）。"""
    joined = "".join((a or "").strip() for a in user_answers if (a or "").strip()).strip()
    if not joined:
        return False
    if len(joined) < MIN_ANSWER_CHARS:
        normalized = "".join(c for c in joined if c not in " \t\n\r，。！？、；：\"\"''")
        if normalized in _GREETING_ONLY or not normalized:
            return False
        # 极短内容一律视为无效
        return False
    return True


@bp.post("/evaluation/fluency")
def fluency():
    payload = request.get_json(silent=True) or {}
    word_list = payload.get("word_list") or []
    pause_threshold = float(payload.get("pause_threshold") or 1.4)

    if not isinstance(word_list, list) or len(word_list) == 0:
        return jsonify({"error": "word_list must be a non-empty list"}), 400

    svc = FluencyService()
    rep = svc.score(word_list=word_list, pause_threshold=pause_threshold)
    return jsonify(
        {
            "total_score": rep.total_score,
            "net_wpm": rep.net_wpm,
            "speed_score": rep.speed_score,
            "fluency_score": rep.fluency_score,
            "filler_count": rep.filler_count,
            "detected_fillers": rep.detected_fillers,
            "pause_count": rep.pause_count,
            "evaluation": rep.evaluation,
            "chunks": rep.chunks,
            "pauses": rep.pauses,
        }
    )

@bp.post("/evaluation/fluency_text")
def fluency_text():
    payload = request.get_json(silent=True) or {}
    text = payload.get("text") or ""
    duration_sec = payload.get("duration_sec") or None

    if not isinstance(text, str) or not text.strip():
        return jsonify({"error": "text is required"}), 400

    svc = FluencyService()
    rep = svc.score_from_text(text=text, duration_sec=float(duration_sec) if duration_sec else None)
    return jsonify(
        {
            "total_score": rep.total_score,
            "net_wpm": rep.net_wpm,
            "speed_score": rep.speed_score,
            "fluency_score": rep.fluency_score,
            "filler_count": rep.filler_count,
            "detected_fillers": rep.detected_fillers,
            "pause_count": rep.pause_count,
            "evaluation": rep.evaluation,
        }
    )

@bp.post("/evaluation/emotion")
def emotion():
    payload = request.get_json(silent=True) or {}
    counts = payload.get("counts") or {}
    frames = payload.get("frames") or []

    if not isinstance(counts, dict) and not isinstance(frames, list):
        return jsonify({"error": "provide counts(dict) or frames(list)"}), 400

    svc = EmotionService()
    rep = svc.score(counts=counts if isinstance(counts, dict) else {}, frames=frames if isinstance(frames, list) else [])
    return jsonify(
        {
            "score": rep.score,
            "dominant": rep.dominant,
            "distribution": rep.distribution,
            "stability": rep.stability,
            "notes": rep.notes,
        }
    )


@bp.post("/evaluation/emotion_frame")
def emotion_frame():
    """
    使用 @my_work 的表情识别模型，对单帧图像进行情绪分类。
    前端可以在面试过程中定期截图上传该接口，自己在前端累计 counts，
    最终在 /evaluation/final 中一次性提交。
    """
    file = request.files.get("frame")
    if file is None:
        return jsonify({"error": "file field 'frame' is required"}), 400

    data = file.read()
    if not data:
        return jsonify({"error": "empty file"}), 400

    # 解码为 OpenCV BGR 图像
    arr = np.frombuffer(data, dtype="uint8")
    frame = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    if frame is None:
        return jsonify({"error": "failed to decode image"}), 400

    global _emotion_unavailable_logged
    try:
        model = get_emotion_model()
    except Exception as e:
        if not _emotion_unavailable_logged:
            logger.warning("评分：情绪模型不可用，本次表情分析跳过（%s）", e)
            _emotion_unavailable_logged = True
        return jsonify({"label": "unknown", "confidence": 0.0}), 200

    if model is None:
        return jsonify({"label": "unknown", "confidence": 0.0}), 200

    try:
        pred = model.predict(frame)
    except Exception as e:
        if not _emotion_unavailable_logged:
            logger.warning("评分：情绪推理失败，本次表情分析跳过（%s）", e)
            _emotion_unavailable_logged = True
        return jsonify({"label": "unknown", "confidence": 0.0}), 200
    if pred is None:
        return jsonify({"label": "unknown", "confidence": 0.0}), 200

    return jsonify({"label": pred.label, "confidence": pred.confidence})


def _resolve_interview_type(payload: dict) -> str:
    """
    优先根据前端入口 interview_source 判定，避免 interview_type 被错传或遗漏。
    digital_human -> video；text_chat -> text；否则回退到 interview_type 字段。
    """
    raw_src = str(payload.get("interview_source") or "").strip().lower().replace("-", "_")
    if raw_src in ("digital_human", "video_interview", "digitalhuman"):
        return "video"
    if raw_src in ("text_chat", "text_interview"):
        return "text"
    it = str(payload.get("interview_type") or "video").strip().lower()
    return it if it in ("text", "video") else "video"


@bp.post("/evaluation/score")
@require_auth
def score():
    payload = request.get_json(silent=True) or {}
    transcript = payload.get("transcript") or []
    job = payload.get("job") or None
    session_id = (payload.get("session_id") or "").strip() or None
    interview_type = _resolve_interview_type(payload)
    resume_score = payload.get("resume_score")
    fluency = payload.get("fluency") or None
    emotion = payload.get("emotion") or None

    if not isinstance(transcript, list) or len(transcript) == 0:
        return jsonify({"error": "transcript must be a non-empty list"}), 400

    user_id = int(get_current_user_id())
    svc = ScoringService()
    res = svc.score(
        transcript=transcript,
        job=job,
        interview_type=interview_type,
        resume_score=resume_score,
        fluency=fluency,
        emotion=emotion,
    )

    if session_id:
        db = get_db()
        try:
            s = get_or_create_owned_session(db, user_id=user_id, session_id=session_id, job=job)
            if s is None:
                return jsonify({"error": "forbidden"}), 403

            db.add(
                EvaluationResult(
                    session_id_fk=s.id,
                    total=res.total,
                    dimensions_json=json.dumps(res.dimensions, ensure_ascii=False),
                    reasoning=res.reasoning,
                    model=res.model,
                    interview_type=interview_type,
                    status="ok",
                    pdf_path="",
                    next_plan=getattr(res, "next_plan", "") or "",
                    fluency_json=json.dumps(fluency, ensure_ascii=False) if fluency else "{}",
                    emotion_json=json.dumps(emotion, ensure_ascii=False) if emotion else "{}",
                    emotion_counts_json="{}",
                )
            )

            # Persist the actual interview transcript so records/imports only use real interview data.
            db.query(InterviewMessage).filter(InterviewMessage.session_id_fk == s.id).delete()
            for item in transcript:
                role = str((item or {}).get("role", "")).strip() or "assistant"
                content = str((item or {}).get("content", "")).strip()
                if not content:
                    continue
                db.add(InterviewMessage(session_id_fk=s.id, role=role, content=content))
            db.commit()
        except SQLAlchemyError:
            db.rollback()
    return jsonify(
        {
            "total": res.total,
            "dimensions": res.dimensions,
            "reasoning": res.reasoning,
            "next_plan": getattr(res, "next_plan", "") or "",
            "model": res.model,
        }
    )


@bp.post("/evaluation/final")
@require_auth
def final_score():
    """
    一次性综合评分：
    - transcript: 面试对话（数字人问答）
    - job: 岗位名称（可选）
    - fluency_text: 文本版表达力评分输入（没有 RTASR 时的兜底）
    - duration_sec: 本次答辩用时（秒，可选）
    - emotion_counts: 表情统计（将来可接入 my_work/emotion_recognition 的结果）
    """
    payload = request.get_json(silent=True) or {}
    transcript = payload.get("transcript") or []
    job = payload.get("job") or None
    session_id = (payload.get("session_id") or "").strip() or None
    interview_type = _resolve_interview_type(payload)
    resume_score = payload.get("resume_score")
    fluency_text = (payload.get("fluency_text") or "").strip()
    duration_sec = payload.get("duration_sec") or None
    emotion_counts = payload.get("emotion_counts") or {}
    generate_pdf = bool(payload.get("generate_pdf", False))

    if not isinstance(transcript, list) or len(transcript) == 0:
        return jsonify({"error": "transcript must be a non-empty list"}), 400
    user_answers = [
        str((item or {}).get("content", "")).strip()
        for item in transcript
        if str((item or {}).get("role", "")).strip().lower() == "user"
    ]
    has_valid_answer = _is_substantive_answer(user_answers)
    if not has_valid_answer:
        empty_dimensions = {
            "岗位匹配度": 0,
            "专业硬实力": 0,
            "逻辑与思维": 0,
        }
        if interview_type != "text":
            empty_dimensions["语言表达力"] = 0
            empty_dimensions["情感与仪态"] = 0
        no_data_reasoning = "作答不足：本次未检测到有效候选人回答，按规则不生成有效评分。"
        res_payload = {
            "total": 0,
            "dimensions": empty_dimensions,
            "reasoning": no_data_reasoning,
            "pdf_path": None,
            "status": "insufficient_data",
        }
        if session_id:
            db = get_db()
            user_id = int(get_current_user_id())
            try:
                s = get_or_create_owned_session(db, user_id=user_id, session_id=session_id, job=job)
                if s is None:
                    return jsonify({"error": "forbidden"}), 403
                db.add(
                    EvaluationResult(
                        session_id_fk=s.id,
                        total=0,
                        dimensions_json=json.dumps(empty_dimensions, ensure_ascii=False),
                        reasoning=no_data_reasoning,
                        model="rule-empty",
                        interview_type=interview_type,
                        status="insufficient_data",
                        pdf_path="",
                        next_plan="",
                        fluency_json="{}",
                        emotion_json="{}",
                        emotion_counts_json=json.dumps(
                            emotion_counts if isinstance(emotion_counts, dict) else {},
                            ensure_ascii=False,
                        ),
                    )
                )
                db.query(InterviewMessage).filter(InterviewMessage.session_id_fk == s.id).delete()
                for item in transcript:
                    role = str((item or {}).get("role", "")).strip() or "assistant"
                    content = str((item or {}).get("content", "")).strip()
                    if not content:
                        continue
                    db.add(InterviewMessage(session_id_fk=s.id, role=role, content=content))
                db.commit()
            except SQLAlchemyError:
                db.rollback()
        return jsonify(res_payload)

    # 1) 语言维度：暂时用文本估算版（以后可替换为 RTASR 真实 word_list）
    fluency_report = None
    if fluency_text:
        flu_svc = FluencyService()
        flu_rep = flu_svc.score_from_text(
            text=fluency_text,
            duration_sec=float(duration_sec) if duration_sec else None,
        )
        fluency_report = {
            "total_score": flu_rep.total_score,
            "net_wpm": flu_rep.net_wpm,
            "speed_score": flu_rep.speed_score,
            "fluency_score": flu_rep.fluency_score,
            "filler_count": flu_rep.filler_count,
            "detected_fillers": flu_rep.detected_fillers,
            "pause_count": flu_rep.pause_count,
            "evaluation": flu_rep.evaluation,
        }

    # 2) 表情维度：接入 emotion_service（将来可替换为 my_work 的真实统计）
    emotion_report = None
    if isinstance(emotion_counts, dict) and emotion_counts:
        emo_svc = EmotionService()
        emo_rep = emo_svc.score(counts=emotion_counts, frames=[])
        emotion_report = {
            "score": emo_rep.score,
            "dominant": emo_rep.dominant,
            "distribution": emo_rep.distribution,
            "stability": emo_rep.stability,
            "notes": emo_rep.notes,
        }

    # 3) 内容维度 + 综合分：仍然用 DeepSeek + RAG
    svc = ScoringService()
    res = svc.score(
        transcript=transcript,
        job=job,
        interview_type=interview_type,
        resume_score=resume_score,
        fluency=fluency_report,
        emotion=emotion_report,
    )

    pdf_path = None

    if session_id:
        db = get_db()
        user_id = int(get_current_user_id())
        eval_row = None
        try:
            s = get_or_create_owned_session(db, user_id=user_id, session_id=session_id, job=job)
            if s is None:
                return jsonify({"error": "forbidden"}), 403

            duration_sec_val = int(duration_sec) if duration_sec is not None else None
            eval_row = EvaluationResult(
                session_id_fk=s.id,
                total=res.total,
                dimensions_json=json.dumps(res.dimensions, ensure_ascii=False),
                reasoning=res.reasoning,
                model=res.model,
                interview_type=interview_type,
                status="ok",
                pdf_path="",
                duration_sec=duration_sec_val,
                next_plan=getattr(res, "next_plan", None) or "",
                fluency_json=json.dumps(fluency_report, ensure_ascii=False) if fluency_report else "{}",
                emotion_json=json.dumps(emotion_report, ensure_ascii=False) if emotion_report else "{}",
                emotion_counts_json=json.dumps(
                    emotion_counts if isinstance(emotion_counts, dict) else {},
                    ensure_ascii=False,
                ),
            )
            db.add(eval_row)

            db.query(InterviewMessage).filter(InterviewMessage.session_id_fk == s.id).delete()
            for item in transcript:
                role = str((item or {}).get("role", "")).strip() or "assistant"
                content = str((item or {}).get("content", "")).strip()
                if not content:
                    continue
                db.add(InterviewMessage(session_id_fk=s.id, role=role, content=content))
            db.flush()
        except SQLAlchemyError:
            db.rollback()
            eval_row = None

        # 仅在显式请求时生成 PDF 报告
        if generate_pdf:
            try:
                pdf_path = generate_evaluation_pdf(
                    session_id=session_id,
                    job=job,
                    overall={
                        "total": res.total,
                        "dimensions": res.dimensions,
                        "reasoning": res.reasoning,
                        "model": res.model,
                        "next_plan": getattr(res, "next_plan", "") or "",
                    },
                    fluency=fluency_report,
                    emotion=emotion_report,
                    transcript=transcript,
                    interview_type=interview_type,
                )
            except Exception as e:
                logger.exception("评分：PDF 生成失败，不影响评分返回: %s", str(e))
                pdf_path = None
        try:
            if eval_row is not None:
                eval_row.pdf_path = pdf_path or ""
            db.commit()
        except SQLAlchemyError:
            db.rollback()

    return jsonify(
        {
            "total": res.total,
            "dimensions": res.dimensions,
            "reasoning": res.reasoning,
            "next_plan": getattr(res, "next_plan", "") or "",
            "pdf_path": pdf_path,
            "status": "ok",
        }
    )

