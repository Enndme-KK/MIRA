from __future__ import annotations

from datetime import date, datetime

from sqlalchemy import Boolean, Date, DateTime, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class UserAccount(Base):
    __tablename__ = "user_accounts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(128), default="新用户")
    password_hash: Mapped[str] = mapped_column(String(255))
    avatar: Mapped[str | None] = mapped_column(String(512), nullable=True)
    career_directions: Mapped[str] = mapped_column(Text, default="[]")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    is_admin: Mapped[bool] = mapped_column(Boolean, default=False)
    last_seen_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True, default=None)

    sessions: Mapped[list["SessionOwnership"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )


class InterviewSession(Base):
    __tablename__ = "interview_sessions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    session_id: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    job: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    messages: Mapped[list["InterviewMessage"]] = relationship(
        back_populates="session", cascade="all, delete-orphan"
    )
    evaluations: Mapped[list["EvaluationResult"]] = relationship(
        back_populates="session", cascade="all, delete-orphan"
    )
    owners: Mapped[list["SessionOwnership"]] = relationship(
        back_populates="session", cascade="all, delete-orphan"
    )


class InterviewMessage(Base):
    __tablename__ = "interview_messages"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    session_id_fk: Mapped[int] = mapped_column(ForeignKey("interview_sessions.id"))
    role: Mapped[str] = mapped_column(String(32))  # user / assistant / system
    content: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    session: Mapped[InterviewSession] = relationship(back_populates="messages")


class EvaluationResult(Base):
    __tablename__ = "evaluation_results"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    session_id_fk: Mapped[int] = mapped_column(ForeignKey("interview_sessions.id"))

    total: Mapped[int] = mapped_column(Integer, default=0)
    dimensions_json: Mapped[str] = mapped_column(Text, default="{}")
    reasoning: Mapped[str] = mapped_column(Text, default="")
    model: Mapped[str] = mapped_column(String(128), default="")
    interview_type: Mapped[str] = mapped_column(String(16), default="video")
    status: Mapped[str] = mapped_column(String(32), default="ok")
    pdf_path: Mapped[str] = mapped_column(String(512), default="")
    duration_sec: Mapped[int | None] = mapped_column(Integer, nullable=True, default=None)

    next_plan: Mapped[str | None] = mapped_column(Text, nullable=True)
    fluency_json: Mapped[str | None] = mapped_column(Text, nullable=True)
    emotion_json: Mapped[str | None] = mapped_column(Text, nullable=True)
    emotion_counts_json: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    session: Mapped[InterviewSession] = relationship(back_populates="evaluations")


class SessionOwnership(Base):
    __tablename__ = "session_ownerships"
    __table_args__ = (UniqueConstraint("user_id_fk", "session_id_fk", name="uq_user_session"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id_fk: Mapped[int] = mapped_column(ForeignKey("user_accounts.id"), index=True)
    session_id_fk: Mapped[int] = mapped_column(ForeignKey("interview_sessions.id"), index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    user: Mapped[UserAccount] = relationship(back_populates="sessions")
    session: Mapped[InterviewSession] = relationship(back_populates="owners")


class CommunityPost(Base):
    __tablename__ = "community_posts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(255), index=True)
    author: Mapped[str] = mapped_column(String(128), default="匿名用户")
    content: Mapped[str] = mapped_column(Text)
    summary: Mapped[str] = mapped_column(Text, default="")
    category: Mapped[str] = mapped_column(String(64), default="技术问答", index=True)
    avatar: Mapped[str] = mapped_column(String(512), default="/src/assets/images/user.png")
    tags: Mapped[str] = mapped_column(String(255), default="")
    views: Mapped[int] = mapped_column(Integer, default=0)
    likes: Mapped[int] = mapped_column(Integer, default=0)
    source_url: Mapped[str | None] = mapped_column(String(1024), nullable=True, unique=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)

    replies: Mapped[list["CommunityReply"]] = relationship(
        back_populates="post", cascade="all, delete-orphan"
    )


class CommunityReply(Base):
    __tablename__ = "community_replies"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    post_id_fk: Mapped[int] = mapped_column(ForeignKey("community_posts.id"), index=True)
    author: Mapped[str] = mapped_column(String(128), default="匿名用户")
    content: Mapped[str] = mapped_column(Text)
    avatar: Mapped[str] = mapped_column(String(512), default="/src/assets/images/user.png")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    post: Mapped[CommunityPost] = relationship(back_populates="replies")


class KnowledgeArticle(Base):
    __tablename__ = "knowledge_articles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(255), index=True)
    summary: Mapped[str] = mapped_column(Text, default="")
    content: Mapped[str] = mapped_column(Text, default="")
    author: Mapped[str] = mapped_column(String(128), default="匿名作者")
    category: Mapped[str] = mapped_column(String(64), default="八股文", index=True)
    tags: Mapped[str] = mapped_column(String(255), default="")
    read_time: Mapped[str] = mapped_column(String(32), default="5分钟")
    views: Mapped[int] = mapped_column(Integer, default=0)
    likes: Mapped[int] = mapped_column(Integer, default=0)
    comments: Mapped[int] = mapped_column(Integer, default=0)
    source_url: Mapped[str | None] = mapped_column(String(1024), nullable=True, unique=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)


class PracticeSession(Base):
    __tablename__ = "practice_sessions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id_fk: Mapped[int] = mapped_column(ForeignKey("user_accounts.id"), index=True)
    job_name: Mapped[str] = mapped_column(String(128), default="通用岗位")
    status: Mapped[str] = mapped_column(String(32), default="ongoing", index=True)
    total_questions: Mapped[int] = mapped_column(Integer, default=5)
    current_index: Mapped[int] = mapped_column(Integer, default=0)
    correct_count: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True, default=None)

    # 专项训练：完整版练习报告缓存（只生成一次）
    training_report_json: Mapped[str] = mapped_column(Text, default="")  # {"session":..., "wrong_questions":[...]}
    training_advice: Mapped[str] = mapped_column(Text, default="")
    training_advice_model: Mapped[str] = mapped_column(String(128), default="")
    training_advice_generated_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True, default=None)

    questions: Mapped[list["PracticeQuestion"]] = relationship(
        back_populates="session", cascade="all, delete-orphan"
    )
    answers: Mapped[list["PracticeAnswer"]] = relationship(
        back_populates="session", cascade="all, delete-orphan"
    )


class PracticeQuestion(Base):
    __tablename__ = "practice_questions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    session_id_fk: Mapped[int] = mapped_column(ForeignKey("practice_sessions.id"), index=True)
    bank_question_id_fk: Mapped[int | None] = mapped_column(
        ForeignKey("practice_bank_questions.id"), nullable=True, default=None, index=True
    )
    order_no: Mapped[int] = mapped_column(Integer, default=1)
    stem: Mapped[str] = mapped_column(Text)
    options_json: Mapped[str] = mapped_column(Text, default="[]")
    correct_answer: Mapped[str] = mapped_column(String(4), default="A")
    explanation: Mapped[str] = mapped_column(Text, default="")
    category: Mapped[str] = mapped_column(String(64), default="基础")

    session: Mapped[PracticeSession] = relationship(back_populates="questions")
    bank_question: Mapped["PracticeBankQuestion | None"] = relationship()


class PracticeAnswer(Base):
    __tablename__ = "practice_answers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    session_id_fk: Mapped[int] = mapped_column(ForeignKey("practice_sessions.id"), index=True)
    question_id_fk: Mapped[int] = mapped_column(ForeignKey("practice_questions.id"), index=True)
    user_answer: Mapped[str] = mapped_column(String(4), default="")
    is_correct: Mapped[bool] = mapped_column(Boolean, default=False)
    analysis: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    session: Mapped[PracticeSession] = relationship(back_populates="answers")


class SkillProfile(Base):
    __tablename__ = "skill_profiles"
    __table_args__ = (UniqueConstraint("user_id_fk", "dimension", name="uq_user_dimension"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id_fk: Mapped[int] = mapped_column(ForeignKey("user_accounts.id"), index=True)
    dimension: Mapped[str] = mapped_column(String(64), index=True)
    total_answered: Mapped[int] = mapped_column(Integer, default=0)
    correct_answered: Mapped[int] = mapped_column(Integer, default=0)
    accuracy: Mapped[int] = mapped_column(Integer, default=0)
    last_updated: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class PlatformMetrics(Base):
    """Singleton row id=1：历史最高并发（登录用户滑动窗口计数）。"""

    __tablename__ = "platform_metrics"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=False, default=1)
    max_concurrent_users: Mapped[int] = mapped_column(Integer, default=0)
    max_concurrent_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True, default=None)


class UserActivityDay(Base):
    """按 UTC 日期记录用户活跃，用于 DAU 趋势。"""

    __tablename__ = "user_activity_days"

    user_id_fk: Mapped[int] = mapped_column(ForeignKey("user_accounts.id"), primary_key=True)
    activity_date: Mapped[date] = mapped_column(Date, primary_key=True)


class AdminEvent(Base):
    __tablename__ = "admin_events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)
    event_type: Mapped[str] = mapped_column(String(64), default="info")
    message: Mapped[str] = mapped_column(String(512), default="")


class PracticeBankQuestion(Base):
    __tablename__ = "practice_bank_questions"
    __table_args__ = (UniqueConstraint("source_path", name="uq_practice_bank_source_path"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(255), index=True)
    source_name: Mapped[str] = mapped_column(String(64), default="notes")
    source_url: Mapped[str] = mapped_column(String(1024), default="")
    source_path: Mapped[str] = mapped_column(String(512), default="", index=True)

    # raw materials
    stem_md: Mapped[str] = mapped_column(Text, default="")
    solution_md: Mapped[str] = mapped_column(Text, default="")

    # MCQ fields (generated)
    options_json: Mapped[str] = mapped_column(Text, default="[]")
    correct_answer: Mapped[str] = mapped_column(String(4), default="")
    explanation: Mapped[str] = mapped_column(Text, default="")

    # LLM cached explanation (avoid repeated paid calls)
    llm_explanation: Mapped[str] = mapped_column(Text, default="")
    llm_model: Mapped[str] = mapped_column(String(128), default="")
    llm_generated_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True, default=None)

    # generation status (offline pipeline)
    generation_status: Mapped[str] = mapped_column(String(16), default="ready", index=True)  # ready|pending|failed
    generation_error: Mapped[str] = mapped_column(String(255), default="")
    generation_tries: Mapped[int] = mapped_column(Integer, default=0)

    category: Mapped[str] = mapped_column(String(64), default="算法", index=True)
    difficulty: Mapped[int] = mapped_column(Integer, default=2, index=True)  # 1-5
    tags: Mapped[str] = mapped_column(String(255), default="")  # csv

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class UserFavorite(Base):
    __tablename__ = "user_favorites"
    __table_args__ = (
        UniqueConstraint("user_id_fk", "target_type", "target_id", name="uq_user_favorite"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id_fk: Mapped[int] = mapped_column(ForeignKey("user_accounts.id"), index=True)
    target_type: Mapped[str] = mapped_column(String(16), index=True)  # post|article
    target_id: Mapped[int] = mapped_column(Integer, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)


class PracticeUserBankProgress(Base):
    """
    用于专项训练抽题策略：
    - wrong_pending=1：上一次做错 -> 下次必出直到做对一次清除
    - last_is_correct：最近一次作答是否正确
    """

    __tablename__ = "practice_user_bank_progress"
    __table_args__ = (
        UniqueConstraint("user_id_fk", "bank_question_id_fk", name="uq_user_bank_progress"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id_fk: Mapped[int] = mapped_column(ForeignKey("user_accounts.id"), index=True)
    bank_question_id_fk: Mapped[int] = mapped_column(ForeignKey("practice_bank_questions.id"), index=True)
    category: Mapped[str] = mapped_column(String(64), default="", index=True)
    wrong_pending: Mapped[bool] = mapped_column(Boolean, default=False, index=True)
    last_is_correct: Mapped[bool] = mapped_column(Boolean, default=False, index=True)
    wrong_count: Mapped[int] = mapped_column(Integer, default=0)
    correct_count: Mapped[int] = mapped_column(Integer, default=0)
    last_answered_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True, default=None, index=True)
