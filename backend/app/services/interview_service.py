from __future__ import annotations

import logging
import re
import threading
from dataclasses import dataclass, field

from ..core.config import settings
from ..providers.llm.siliconflow import SiliconFlowClient
from .rag.retriever import RagRetriever

logger = logging.getLogger("app")


@dataclass(frozen=True)
class InterviewResult:
    reply: str
    sources: list[dict]
    model: str
    used_kb: bool
    stage: str
    question_count: int
    total_questions: int
    target_job: str | None


class InterviewService:
    _state_lock = threading.Lock()
    _session_state: dict[str, "InterviewSessionState"] = {}

    @classmethod
    def active_session_count(cls) -> int:
        with cls._state_lock:
            return len(cls._session_state)

    def __init__(self) -> None:
        self._llm = SiliconFlowClient()
        self._rag: RagRetriever | None = None

    def respond(
        self,
        *,
        messages: list[dict],
        mode: str = "interview",
        session_id: str | None = None,
        job: str | None = None,
    ) -> InterviewResult:
        last_user = next((m for m in reversed(messages) if m.get("role") == "user"), None)
        last_user_text = str((last_user or {}).get("content", "")).strip() if last_user else ""
        query_text = last_user_text or (job or "")
        chunks = self._query_rag_safe(query_text) if query_text else []
        context = "\n\n".join([c.content for c in chunks])
        used_kb = bool(chunks)

        if mode == "assistant":
            reply = self._assistant_reply(messages=messages, context=context, used_kb=used_kb)
            return InterviewResult(
                reply=reply.content,
                sources=[{"source": c.source, "snippet": c.content[:200]} for c in chunks],
                model=reply.model,
                used_kb=used_kb,
                stage="assistant",
                question_count=0,
                total_questions=0,
                target_job=job,
            )

        state = self._get_or_create_state(session_id=session_id)
        if job and not state.target_job:
            state.target_job = job

        # stage transition
        if state.stage == "waiting_intro":
            if not last_user_text:
                reply_text = "请先做一个简短的自我介绍，并告诉我你想面试的岗位。"
                return self._result_from_text(reply_text, chunks, state, used_kb=used_kb)
            state.candidate_profile = self._merge_profile(state.candidate_profile, last_user_text)
            extracted_job = self._extract_job_by_llm(last_user_text) or self._extract_job(last_user_text)
            if extracted_job or state.target_job:
                state.target_job = extracted_job or state.target_job
                state.stage = "interviewing"
            else:
                state.stage = "waiting_job"
                reply_text = "我已经收到你的自我介绍。请明确告诉我你想面试的岗位名称（例如：后端开发工程师）。"
                return self._result_from_text(reply_text, chunks, state, used_kb=used_kb)

        elif state.stage == "waiting_job":
            state.candidate_profile = self._merge_profile(state.candidate_profile, last_user_text)
            extracted_job = self._extract_job_by_llm(last_user_text) or self._extract_job(last_user_text)
            if extracted_job:
                state.target_job = extracted_job
                state.stage = "interviewing"
            else:
                reply_text = "还没有识别到你的目标岗位，请再说一次你要面试的岗位。"
                return self._result_from_text(reply_text, chunks, state, used_kb=used_kb)

        if state.stage == "finished":
            reply_text = "本轮面试已完成。你可以点击“答辩结束，生成综合评分”，或点击“加6题”继续追问。"
            return self._result_from_text(reply_text, chunks, state, used_kb=used_kb)

        total_questions = self._total_questions(state)
        if state.question_count >= total_questions:
            state.stage = "finished"
            reply_text = f"今天的面试提问已完成（共{total_questions}问）。你可以点击“答辩结束，生成综合评分”，或点击“加6题”继续追问。"
            return self._result_from_text(reply_text, chunks, state, used_kb=used_kb)

        # 自我介绍后固定先问2题，再进入动态追问（总计默认 6 题，可扩展）
        opening_questions = self._opening_questions(state.target_job)
        if state.question_count < 2 and state.question_count < len(opening_questions):
            question = opening_questions[state.question_count]
            feedback = "收到。"
            reply_model = settings.siliconflow_model
        else:
            reply = self._interviewer_reply(messages=messages, state=state, context=context, used_kb=used_kb, chunks=chunks)
            feedback, question = self._split_feedback_and_question(reply.content)
            question = self._pick_single_question(question)

            # avoid repeating the same question
            if self._is_repeated_question(question, state):
                repair_reply = self._interviewer_reply(
                    messages=messages,
                    state=state,
                    context=context,
                    used_kb=used_kb,
                    force_avoid=state.asked_questions,
                    chunks=chunks,
                )
                feedback, question = self._split_feedback_and_question(repair_reply.content)
                question = self._pick_single_question(question)
                reply_model = repair_reply.model
            else:
                reply_model = reply.model

        state.question_count += 1
        state.asked_questions.append(question)
        current_no = state.question_count
        if current_no <= 1:
            final_reply = f"第1问（基础了解）：{question}"
        elif current_no <= 2:
            final_reply = f"第2问（基础了解）：{question}"
        else:
            final_reply = f"上一题点评：{feedback}\n第{current_no}问（动态追问）：{question}"
        if current_no >= total_questions:
            state.stage = "finished"
            final_reply = (
                f"{final_reply}\n\n这是当前最后一问（第{total_questions}问）。回答后请点击“答辩结束，生成综合评分”；如需继续可点击“加6题”。"
            )

        return InterviewResult(
            reply=final_reply,
            sources=[{"source": c.source, "snippet": c.content[:200]} for c in chunks],
            model=reply_model,
            used_kb=used_kb,
            stage=state.stage,
            question_count=state.question_count,
            total_questions=total_questions,
            target_job=state.target_job,
        )

    def _assistant_reply(self, *, messages: list[dict], context: str, used_kb: bool):
        system = (
            "你是一名专业的 AI 面试辅导助手。"
            "用户提问时，请优先直接、清晰地给出答案与建议，再根据需要做简短解释。"
            "不要把问题反问回用户。"
        )
        kb_hint = "本轮已命中知识库，请优先依据知识库内容作答。" if used_kb else "本轮未命中知识库，请基于通用知识直接作答，不要声称基于知识库。"
        llm_messages = [{"role": "system", "content": system}]
        for m in messages:
            role = m.get("role")
            content = m.get("content", "")
            if role in ("system", "user", "assistant"):
                llm_messages.append({"role": role, "content": content})
        if used_kb:
            llm_messages.append({"role": "user", "content": f"【知识库片段】\n{context}\n\n请直接回答用户问题。{kb_hint}"})
        else:
            llm_messages.append({"role": "user", "content": kb_hint})
        return self._llm.chat(messages=llm_messages, temperature=0.25)

    def _interviewer_reply(
        self,
        *,
        messages: list[dict],
        state: "InterviewSessionState",
        context: str,
        used_kb: bool,
        chunks,
        force_avoid: list[str] | None = None,
    ):
        system = (
            "你是一位严格但友好的技术面试官。"
            "你必须在输出中先点评候选人上一题回答的专业性，再给出下一题。"
            "【上一题点评】必须是2-3句话，至少40字，包含1个明确优点和1个可改进点。"
            "下一题必须只有1个问题（只允许一个问号），并与目标岗位强相关。"
            "禁止重复已经问过的问题。"
            "严格输出格式：\n【上一题点评】<点评文本>\n【下一题】<一个问题>"
        )
        llm_messages = [{"role": "system", "content": system}]
        for m in messages:
            role = m.get("role")
            content = m.get("content", "")
            if role in ("system", "user", "assistant"):
                llm_messages.append({"role": role, "content": content})

        resume_context = self._extract_resume_snippets(chunks)
        used_kb_tip = (
            f"【知识库片段】\n{context}\n"
            if used_kb
            else "【知识库片段】\n（本轮未命中，不要声称基于知识库）\n"
        )
        avoid_tip = ""
        if force_avoid:
            avoid_tip = "以下问题已经问过，必须避开：\n- " + "\n- ".join(force_avoid[-8:])

        last_user_answer = ""
        for m in reversed(messages):
            if m.get("role") == "user":
                last_user_answer = str(m.get("content", "")).strip()
                break

        prompt = (
            f"目标岗位：{state.target_job or '未指定'}\n"
            f"当前题号：第{state.question_count + 1}问（当前总题数上限 {self._total_questions(state)}）\n"
            f"【岗位能力要求】\n{self._job_requirements_text(state.target_job)}\n"
            f"【候选人语音/自述简历摘要】\n{state.candidate_profile or '（暂无）'}\n"
            f"【候选人上一题回答】\n{last_user_answer or '（暂无）'}\n"
            f"【上传简历相关片段】\n{resume_context}\n"
            f"{used_kb_tip}\n{avoid_tip}\n"
            "你必须仅输出一个问题，且问题要紧扣岗位、简历和上一题回答。请严格按格式输出。"
        )
        llm_messages.append({"role": "user", "content": prompt})
        return self._llm.chat(messages=llm_messages, temperature=0.25)

    def _result_from_text(self, text: str, chunks, state: "InterviewSessionState", *, used_kb: bool) -> InterviewResult:
        return InterviewResult(
            reply=text,
            sources=[{"source": c.source, "snippet": c.content[:200]} for c in chunks],
            model=settings.siliconflow_model,
            used_kb=used_kb,
            stage=state.stage,
            question_count=state.question_count,
            total_questions=self._total_questions(state),
            target_job=state.target_job,
        )

    def clear_state(self, *, session_id: str | None) -> None:
        key = (session_id or "__default__").strip() or "__default__"
        with self._state_lock:
            self._session_state.pop(key, None)

    def extend_questions(self, *, session_id: str | None, count: int = 6) -> int:
        state = self._get_or_create_state(session_id=session_id)
        state.extra_questions += max(int(count), 0)
        if state.stage == "finished":
            state.stage = "interviewing"
        return self._total_questions(state)

    def _query_rag_safe(self, query_text: str):
        try:
            if self._rag is None:
                self._rag = RagRetriever()
            return self._rag.query(query_text)
        except Exception as exc:
            logger.warning("RAG unavailable, fallback without knowledge base: %s", exc)
            return []

    def _total_questions(self, state: "InterviewSessionState") -> int:
        return 6 + max(state.extra_questions, 0)

    def _opening_questions(self, job: str | None) -> list[str]:
        j = (job or "").lower()
        if "前端" in j:
            return [
                "请你用 STAR 结构，介绍一个你主导的前端项目，并量化结果（性能/转化/稳定性）。",
                "在这个项目中，你做过最关键的一次技术取舍是什么？为什么这样选？",
            ]
        if "算法" in j or "python" in j:
            return [
                "请用 STAR 结构介绍一个你参与的与算法/模型相关的项目，并说明你的角色与可量化的效果。",
                "在该项目中，你做过的最关键的技术选型或优化是什么？请说明权衡与结果。",
            ]
        if "后端" in j or "java" in j:
            return [
                "请用 STAR 结构介绍一个你主导的服务端项目，并量化结果（性能/成本/稳定性）。",
                "在该项目里你做过最重要的一次架构取舍是什么？请说明权衡过程。",
            ]
        return [
            "请用 STAR 结构介绍一个与你目标岗位最相关的项目经历，并量化结果。",
            "请说明你在该项目中的核心职责、关键挑战以及最终产出。",
        ]

    def _get_or_create_state(self, *, session_id: str | None) -> "InterviewSessionState":
        key = (session_id or "__default__").strip() or "__default__"
        with self._state_lock:
            state = self._session_state.get(key)
            if state is None:
                state = InterviewSessionState()
                self._session_state[key] = state
            return state

    def _extract_job(self, text: str) -> str | None:
        clean = text.strip()
        if not clean:
            return None
        patterns = [
            r"(?:面试|应聘|求职|岗位|职位)[：:\s]*([^\n，。；,]{2,20})",
            r"(?:我是|想做|想应聘|目标是)([^\n，。；,]{2,20})(?:工程师|开发|岗位|职位)",
        ]
        for p in patterns:
            m = re.search(p, clean)
            if m:
                job = (m.group(1) or "").strip()
                if job:
                    return job
        # fallback: simple keyword capture
        for role in [
            "后端开发工程师",
            "前端开发工程师",
            "算法工程师",
            "测试工程师",
            "产品经理",
            "数据分析师",
            "运维工程师",
            "Java开发工程师",
            "Python开发工程师",
        ]:
            if role in clean:
                return role
        return None

    def _extract_job_by_llm(self, text: str) -> str | None:
        raw = (text or "").strip()
        if not raw:
            return None
        prompt = (
            "请从下面内容中提取候选人目标岗位名称，只返回岗位名称本身，不要解释。"
            "如果无法判断，只返回“未知”。\n\n"
            f"内容：{raw}"
        )
        try:
            reply = self._llm.chat(
                messages=[
                    {"role": "system", "content": "你是信息抽取助手，只输出一个岗位名或“未知”。"},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.0,
            )
            job = (reply.content or "").strip().replace("岗位：", "").replace("职位：", "")
            job = job.splitlines()[0].strip("。.!！ ")
            if not job or job == "未知":
                return None
            return job[:40]
        except Exception:
            return None

    def _merge_profile(self, old: str, new_piece: str) -> str:
        text = (new_piece or "").strip()
        if not text:
            return old
        merged = f"{old}\n{text}".strip() if old else text
        return merged[-1500:]

    def _extract_resume_snippets(self, chunks) -> str:
        picks: list[str] = []
        for c in chunks or []:
            src = (c.source or "").lower()
            if any(k in src for k in ("简历", "resume", "cv", ".pdf", ".doc", ".docx")):
                picks.append(c.content[:220])
        if not picks:
            return "（未命中上传简历片段）"
        return "\n---\n".join(picks[:3])

    def _job_requirements_text(self, job: str | None) -> str:
        j = (job or "").lower()
        if "后端" in j or "java" in j or "python" in j:
            return "重点考察：系统设计、数据库、并发与性能、接口设计、排障能力。"
        if "前端" in j:
            return "重点考察：工程化、性能优化、组件设计、跨端兼容、网络与安全。"
        if "算法" in j:
            return "重点考察：问题建模、复杂度、机器学习基础、实验与评估。"
        if "测试" in j:
            return "重点考察：测试策略、自动化、质量分析、缺陷定位与回归。"
        if "产品" in j:
            return "重点考察：需求分析、业务抽象、优先级、协作与复盘。"
        return "重点考察：岗位通用能力、项目经验、问题分析与沟通表达。"

    def _split_feedback_and_question(self, text: str) -> tuple[str, str]:
        raw = (text or "").strip()
        if not raw:
            return "回答较简略，建议补充关键技术细节。", "请介绍一个与你目标岗位最相关的项目并说明你的职责。"
        fb = ""
        q = ""
        m_fb = re.search(r"【上一题点评】\s*(.+?)(?:\n|$)", raw, re.S)
        m_q = re.search(r"【下一题】\s*(.+)$", raw, re.S)
        if m_fb:
            fb = m_fb.group(1).strip()
        if m_q:
            q = m_q.group(1).strip()
        if not q:
            q = self._pick_single_question(raw)
        if not fb:
            fb = "你的回答有基础，但可进一步补充岗位相关的关键技术细节与量化结果。"
        if len(fb) < 30:
            fb = f"{fb}。你可以补充更具体的技术实现细节、关键权衡和量化结果，让回答更有说服力。"
        return fb[:260], q[:180]

    def _pick_single_question(self, text: str) -> str:
        raw = (text or "").strip()
        if not raw:
            return "请你结合刚才的自我介绍，说明你在目标岗位上的一个代表性项目。"
        # Keep only first sentence containing question mark.
        parts = re.split(r"(?<=[？?])", raw)
        for part in parts:
            p = part.strip()
            if "？" in p or "?" in p:
                return p
        # force into question format
        first = raw.split("\n", 1)[0].strip()
        if not first.endswith(("？", "?")):
            first = first.rstrip("。.!！") + "？"
        return first

    def _is_repeated_question(self, question: str, state: "InterviewSessionState") -> bool:
        q = re.sub(r"\s+", "", question).strip("？?。.!！")
        existed = [re.sub(r"\s+", "", x).strip("？?。.!！") for x in state.asked_questions]
        return q in existed


@dataclass
class InterviewSessionState:
    stage: str = "waiting_intro"
    question_count: int = 0
    target_job: str | None = None
    asked_questions: list[str] = field(default_factory=list)
    candidate_profile: str = ""
    extra_questions: int = 0

