from __future__ import annotations

import json
import logging
from dataclasses import dataclass

from ...core.config import settings
from ...providers.llm.siliconflow import SiliconFlowClient
from ..rag.retriever import RagRetriever

logger = logging.getLogger("evaluation")


@dataclass(frozen=True)
class ScoreResult:
    total: int
    dimensions: dict
    reasoning: str
    model: str
    next_plan: str = ""


def _user_answer_excerpt(transcript: list[dict], max_total: int = 3500) -> str:
    parts: list[str] = []
    for m in transcript or []:
        if str((m or {}).get("role", "")).strip().lower() != "user":
            continue
        c = str((m or {}).get("content", "")).strip()
        if c:
            parts.append(c[:800])
    joined = "\n---\n".join(parts)
    return joined[:max_total] if joined else ""


def _rag_snippets_for_score(*, job: str | None, transcript: list[dict], top_k: int = 5) -> list[dict]:
    excerpt = _user_answer_excerpt(transcript)
    if not excerpt and not (job or "").strip():
        return []
    query = f"{job or '通用岗位'} 技术面试 候选人作答摘录：\n{excerpt}"
    try:
        retriever = RagRetriever()
        chunks = retriever.query(query)
    except Exception as exc:
        if settings.rag_optional:
            logger.warning("评分：RAG 检索跳过（%s）", exc)
            return []
        raise
    out: list[dict] = []
    for ch in (chunks or [])[:top_k]:
        text = (ch.content or "").strip()
        if not text:
            continue
        out.append({"source": (ch.source or "")[:240], "text": text[:1500]})
    return out


class ScoringService:
    def __init__(self) -> None:
        self._llm = SiliconFlowClient()

    def _expand_reasoning_and_plan(
        self,
        *,
        reasoning: str,
        next_plan: str,
        transcript: list[dict],
        job: str | None,
        final_dims: dict,
        knowledge_snippets: list[dict],
    ) -> tuple[str, str]:
        """若首轮回包过短，第二次调用仅扩写综述与计划（不改变分数）。"""
        system = (
            "你是面试评估报告编辑。根据给定 transcript 与草稿，输出 JSON，键为 reasoning 与 next_plan。"
            "只输出 JSON。正文必须是中文，禁止在字段内再嵌套 JSON。"
            "扩写时不得编造不存在的回答；引用原话须来自 transcript 中 user 角色。"
        )
        user = {
            "job": job or "",
            "merged_dimensions_for_reference": final_dims,
            "knowledge_snippets": knowledge_snippets or [],
            "transcript": transcript,
            "reasoning_draft": reasoning,
            "next_plan_draft": next_plan,
            "requirements": {
                "reasoning": "400 字以上，分 2～4 段；至少 2 处用「」引用候选人原话；可对照 knowledge_snippets 中一条实践建议。",
                "next_plan": "350 字以上；含「短期（约1周）」「中期（约1月）」两节，每节至少 3 条编号行动项；点名本场薄弱点。",
            },
        }
        try:
            reply = self._llm.chat(
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": json.dumps(user, ensure_ascii=False)},
                ],
                temperature=0.25,
            )
            raw = reply.content or ""
            start = raw.find("{")
            if start == -1:
                return reasoning, next_plan
            depth = 0
            for i in range(start, len(raw)):
                if raw[i] == "{":
                    depth += 1
                elif raw[i] == "}":
                    depth -= 1
                    if depth == 0:
                        try:
                            data = json.loads(raw[start : i + 1])
                        except Exception:
                            return reasoning, next_plan
                        r = str(data.get("reasoning", "")).strip() or reasoning
                        n = str(data.get("next_plan", "")).strip() or next_plan
                        return r, n
        except Exception as exc:
            logger.warning("评分：扩写综述/计划失败，沿用首轮回包（%s）", exc)
        return reasoning, next_plan

    def score(
        self,
        *,
        transcript: list[dict],
        job: str | None = None,
        interview_type: str = "video",
        resume_score: float | int | None = None,
        fluency: dict | None = None,
        emotion: dict | None = None,
    ) -> ScoreResult:
        itype = (interview_type or "video").lower()
        schema_dims = {
            "job_match": "0-100（回答内容与岗位要求匹配度）",
            "technical_correctness": "0-100（技术正确性）",
            "knowledge_depth": "0-100（知识深度）",
            "structured_answer": "0-100（回答结构化程度，如 STAR/总分总）",
            "reasoning_rigor": "0-100（思考严密性）",
            "expression": "0-100（语言表达力，若有 fluency 报告可参考）",
        }
        if itype != "text":
            schema_dims["composure"] = "0-100（情感与仪态，若有 emotion 报告可参考）"
        schema = {
            "dimensions": {
                **schema_dims,
            },
            "reasoning": (
                "综合评述（仅在本字段写中文正文，禁止嵌套 JSON）。建议不少于 400 字。"
                "按问答主题或轮次分 2～4 段；至少 2 处用「」直接引用 transcript 里候选人（user）原话；"
                "要结合 fluency_report、emotion_report（若有）说明表达与仪态；"
                "若 knowledge_snippets 非空，至少一处将面试表现与其中一条知识点或最佳实践对照（无则不要编造）。"
            ),
            "next_plan": (
                "提升计划（仅中文正文）。建议不少于 320 字。"
                "必须包含小节「短期（约1周）」与「中期（约1月）」；每节至少 3 条编号行动（1. 2. …），"
                "每条写清练什么、频率、如何检验；须点名本场 1～2 个可观察到的薄弱点（须与对话或低分维度一致）；"
                "若 knowledge_snippets 非空，至少一条建议显式对齐其中要点。"
            ),
        }
        system = (
            "你是资深面试评委。必须基于 transcript 中的真实问答评分，禁止编造候选人未说过的经历。"
            "最终只输出一个 JSON 对象，不要输出 JSON 之外的任何文字。"
            "其中 reasoning、next_plan 两个字段的值必须是完整中文段落（可含换行），"
            "禁止在这两个字段里再塞一层 JSON 或仅列标题。"
        )
        knowledge_snippets = _rag_snippets_for_score(job=job, transcript=transcript)
        user = {
            "job": job or "",
            "interview_type": interview_type,
            "resume_score": resume_score,
            "transcript": transcript,
            "fluency_report": fluency or {},
            "emotion_report": {} if itype == "text" else (emotion or {}),
            "knowledge_snippets": knowledge_snippets,
            "output_schema": schema,
        }
        reply = self._llm.chat(
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": json.dumps(user, ensure_ascii=False)},
            ],
            temperature=0.2,
        )

        raw = reply.content or ""

        def _extract_json(s: str) -> dict:
            try:
                return json.loads(s)
            except Exception:
                pass
            # 尝试提取首个 {...} 块
            start = s.find("{")
            if start == -1:
                return {}
            depth = 0
            for i in range(start, len(s)):
                ch = s[i]
                if ch == "{":
                    depth += 1
                elif ch == "}":
                    depth -= 1
                    if depth == 0:
                        snippet = s[start : i + 1]
                        try:
                            return json.loads(snippet)
                        except Exception:
                            return {}
            return {}

        try:
            data = _extract_json(raw)
            dims = data.get("dimensions", {}) or {}
            reasoning = str(data.get("reasoning", "")).strip()
            next_plan = str(data.get("next_plan", "")).strip()
        except Exception:
            dims = {}
            reasoning = "评分解析失败：模型未返回有效 JSON。"
            next_plan = ""

        def _as_num(v, default: float = 0.0) -> float:
            try:
                return max(0.0, min(100.0, float(v)))
            except Exception:
                return default

        def _heuristic_dims() -> dict:
            answers = [str(m.get("content", "")).strip() for m in (transcript or []) if m.get("role") == "user"]
            joined = "\n".join([a for a in answers if a])
            # 极少输入或纯问候：各维度给低分，避免“只答你好”仍得约 60 分
            _min_chars = 30
            _greeting_only = frozenset({"你好", "您好", "在", "在的", "嗯", "好的", "你好啊", "您好啊", "嗨", "喂", "hi", "hello"})
            if len(joined) < _min_chars:
                normalized = "".join(c for c in joined if c not in " \t\n\r，。！？、；：\"\"''")
                if not normalized or normalized in _greeting_only:
                    return {
                        "job_match": 0.0,
                        "technical_correctness": 0.0,
                        "knowledge_depth": 0.0,
                        "structured_answer": 0.0,
                        "reasoning_rigor": 0.0,
                        "expression": 0.0,
                        "composure": 0.0,
                    }
            q_count = len(answers)
            avg_len = (sum(len(a) for a in answers) / q_count) if q_count else 0.0
            has_star = ("STAR" in joined.upper()) or ("背景" in joined and "结果" in joined)
            tech_terms = ["性能", "并发", "数据库", "缓存", "架构", "接口", "组件", "优化", "算法", "测试"]
            tech_hits = sum(1 for t in tech_terms if t in joined)
            base = 55.0
            depth_bonus = min(20.0, tech_hits * 2.0 + (avg_len / 80.0))
            round_bonus = min(12.0, q_count * 1.5)
            struct_bonus = 8.0 if has_star else 0.0
            total_seed = max(45.0, min(88.0, base + depth_bonus + round_bonus + struct_bonus))
            return {
                "job_match": round(total_seed - 3, 1),
                "technical_correctness": round(total_seed + 2, 1),
                "knowledge_depth": round(total_seed + 1, 1),
                "structured_answer": round(total_seed + (4 if has_star else -2), 1),
                "reasoning_rigor": round(total_seed, 1),
                "expression": round(total_seed - 1, 1),
                "composure": round(total_seed - 1, 1),
            }

        if not isinstance(dims, dict) or len(dims) < 3:
            dims = _heuristic_dims()
            if not reasoning:
                reasoning = "模型输出解析异常，已按真实问答长度、技术关键词覆盖与结构化程度进行规则化评分。"

        # 基础维度
        llm_job_match = _as_num(dims.get("job_match"), 0.0)
        tech_correct = _as_num(dims.get("technical_correctness"), 0.0)
        depth = _as_num(dims.get("knowledge_depth"), 0.0)
        structured = _as_num(dims.get("structured_answer"), 0.0)
        rigor = _as_num(dims.get("reasoning_rigor"), 0.0)
        llm_expression = _as_num(dims.get("expression"), 0.0)
        llm_composure = _as_num(dims.get("composure"), 0.0)
        resume = _as_num(resume_score, llm_job_match)

        # 融合指标
        job_fit = round((resume + llm_job_match) / 2, 1)
        hard_skill = round((tech_correct + depth) / 2, 1)
        logic = round((structured + rigor) / 2, 1)
        expression = round(_as_num((fluency or {}).get("total_score"), llm_expression), 1)
        composure = round(_as_num((emotion or {}).get("score"), llm_composure), 1)

        if itype == "text":
            total = round(job_fit * 0.30 + hard_skill * 0.40 + logic * 0.30)
            final_dims = {
                "岗位匹配度": job_fit,
                "专业硬实力": hard_skill,
                "逻辑与思维": logic,
                "简历分数": round(resume, 1),
                "岗位匹配分": round(llm_job_match, 1),
                "技术正确性": round(tech_correct, 1),
                "知识深度": round(depth, 1),
                "结构化回答": round(structured, 1),
                "思维严密性": round(rigor, 1),
            }
        else:
            total = round(job_fit * 0.20 + hard_skill * 0.30 + logic * 0.20 + expression * 0.15 + composure * 0.15)
            final_dims = {
                "岗位匹配度": job_fit,
                "专业硬实力": hard_skill,
                "逻辑与思维": logic,
                "语言表达力": expression,
                "情感与仪态": composure,
                "简历分数": round(resume, 1),
                "岗位匹配分": round(llm_job_match, 1),
                "技术正确性": round(tech_correct, 1),
                "知识深度": round(depth, 1),
                "结构化回答": round(structured, 1),
                "思维严密性": round(rigor, 1),
            }

        if not reasoning:
            reasoning = "已基于本次真实问答与各维度指标完成评分。"

        min_r, min_n = 280, 220
        if len(reasoning) < min_r or len(next_plan) < min_n:
            reasoning, next_plan = self._expand_reasoning_and_plan(
                reasoning=reasoning,
                next_plan=next_plan,
                transcript=transcript,
                job=job,
                final_dims=final_dims,
                knowledge_snippets=knowledge_snippets,
            )

        job_label = str(job or "").strip() or "目标岗位"
        if not next_plan:
            next_plan = (
                f"短期（约1周）：针对「{job_label}」岗位要求，从本次得分偏低的维度中选 1～2 项，"
                "每天完成 1 次限时口头作答并录音，对照标准答案或资料补漏，连续 5 天。\n"
                f"中期（约1月）：整理 2～3 个与「{job_label}」相关的真实项目或课程案例，"
                "用「背景—任务—行动—结果—复盘」写清要点，每周与同伴或导师模拟 1 次完整面试并迭代表述。"
            )

        total = max(1, int(total))
        return ScoreResult(
            total=total,
            dimensions=final_dims,
            reasoning=reasoning,
            model=reply.model,
            next_plan=next_plan,
        )

