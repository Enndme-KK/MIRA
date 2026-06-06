from __future__ import annotations

from flask import Flask, g
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.orm import sessionmaker

from ..core.config import settings
from .models import Base
import logging

logger = logging.getLogger("db")


_SessionLocal = None


def _ensure_compatible_schema(engine) -> None:
    inspector = inspect(engine)
    if "evaluation_results" not in inspector.get_table_names():
        return
    existing_cols = {col["name"] for col in inspector.get_columns("evaluation_results")}
    alter_statements = []
    if "interview_type" not in existing_cols:
        alter_statements.append("ALTER TABLE evaluation_results ADD COLUMN interview_type VARCHAR(16) DEFAULT 'video'")
    if "status" not in existing_cols:
        alter_statements.append("ALTER TABLE evaluation_results ADD COLUMN status VARCHAR(32) DEFAULT 'ok'")
    if "pdf_path" not in existing_cols:
        alter_statements.append("ALTER TABLE evaluation_results ADD COLUMN pdf_path VARCHAR(512) DEFAULT ''")
    if "duration_sec" not in existing_cols:
        alter_statements.append("ALTER TABLE evaluation_results ADD COLUMN duration_sec INT DEFAULT NULL")
    if "next_plan" not in existing_cols:
        alter_statements.append("ALTER TABLE evaluation_results ADD COLUMN next_plan TEXT")
    if "fluency_json" not in existing_cols:
        alter_statements.append("ALTER TABLE evaluation_results ADD COLUMN fluency_json TEXT")
    if "emotion_json" not in existing_cols:
        alter_statements.append("ALTER TABLE evaluation_results ADD COLUMN emotion_json TEXT")
    if "emotion_counts_json" not in existing_cols:
        alter_statements.append("ALTER TABLE evaluation_results ADD COLUMN emotion_counts_json TEXT")
    if not alter_statements:
        return
    with engine.begin() as conn:
        for stmt in alter_statements:
            conn.execute(text(stmt))


def _ensure_user_accounts_admin_columns(engine) -> None:
    inspector = inspect(engine)
    if "user_accounts" not in inspector.get_table_names():
        return
    existing = {col["name"] for col in inspector.get_columns("user_accounts")}
    url = str(engine.url)
    is_sqlite = url.startswith("sqlite")
    stmts = []
    if "is_admin" not in existing:
        stmts.append(
            "ALTER TABLE user_accounts ADD COLUMN is_admin INTEGER NOT NULL DEFAULT 0"
            if is_sqlite
            else "ALTER TABLE user_accounts ADD COLUMN is_admin TINYINT(1) NOT NULL DEFAULT 0"
        )
    if "last_seen_at" not in existing:
        stmts.append(
            "ALTER TABLE user_accounts ADD COLUMN last_seen_at DATETIME"
            if is_sqlite
            else "ALTER TABLE user_accounts ADD COLUMN last_seen_at DATETIME NULL"
        )
    if "career_directions" not in existing:
        stmts.append(
            "ALTER TABLE user_accounts ADD COLUMN career_directions TEXT DEFAULT '[]'"
            if is_sqlite
            else "ALTER TABLE user_accounts ADD COLUMN career_directions TEXT"
        )
    if not stmts:
        return
    with engine.begin() as conn:
        for stmt in stmts:
            conn.execute(text(stmt))
        if "career_directions" not in existing:
            conn.execute(text("UPDATE user_accounts SET career_directions = '[]' WHERE career_directions IS NULL"))


def _ensure_content_columns(engine) -> None:
    inspector = inspect(engine)
    url = str(engine.url)
    is_sqlite = url.startswith("sqlite")

    if "community_posts" in inspector.get_table_names():
        existing = {col["name"] for col in inspector.get_columns("community_posts")}
        stmts = []
        if "tags" not in existing:
            stmts.append(
                "ALTER TABLE community_posts ADD COLUMN tags VARCHAR(255) DEFAULT ''"
            )
        if "source_url" not in existing:
            stmts.append(
                "ALTER TABLE community_posts ADD COLUMN source_url VARCHAR(1024)"
            )
        with engine.begin() as conn:
            for stmt in stmts:
                conn.execute(text(stmt))

    if "knowledge_articles" in inspector.get_table_names():
        existing = {col["name"] for col in inspector.get_columns("knowledge_articles")}
        stmts = []
        if "source_url" not in existing:
            stmts.append(
                "ALTER TABLE knowledge_articles ADD COLUMN source_url VARCHAR(1024)"
            )
        # 兼容更老版本，缺 tags/read_time 时补齐
        if "tags" not in existing:
            stmts.append(
                "ALTER TABLE knowledge_articles ADD COLUMN tags VARCHAR(255) DEFAULT ''"
            )
        if "read_time" not in existing:
            stmts.append(
                "ALTER TABLE knowledge_articles ADD COLUMN read_time VARCHAR(32) DEFAULT '5分钟'"
            )
        with engine.begin() as conn:
            for stmt in stmts:
                conn.execute(text(stmt))


def _ensure_practice_columns(engine) -> None:
    inspector = inspect(engine)
    url = str(engine.url)
    is_sqlite = url.startswith("sqlite")

    if "practice_bank_questions" in inspector.get_table_names():
        existing = {col["name"] for col in inspector.get_columns("practice_bank_questions")}
        stmts = []
        if "llm_explanation" not in existing:
            stmts.append(
                "ALTER TABLE practice_bank_questions ADD COLUMN llm_explanation TEXT DEFAULT ''"
                if is_sqlite
                else "ALTER TABLE practice_bank_questions ADD COLUMN llm_explanation TEXT"
            )
        if "llm_model" not in existing:
            stmts.append(
                "ALTER TABLE practice_bank_questions ADD COLUMN llm_model VARCHAR(128) DEFAULT ''"
            )
        if "llm_generated_at" not in existing:
            stmts.append(
                "ALTER TABLE practice_bank_questions ADD COLUMN llm_generated_at DATETIME"
                if is_sqlite
                else "ALTER TABLE practice_bank_questions ADD COLUMN llm_generated_at DATETIME NULL"
            )
        if "generation_status" not in existing:
            stmts.append(
                "ALTER TABLE practice_bank_questions ADD COLUMN generation_status VARCHAR(16) DEFAULT 'ready'"
            )
        if "generation_error" not in existing:
            stmts.append(
                "ALTER TABLE practice_bank_questions ADD COLUMN generation_error VARCHAR(255) DEFAULT ''"
            )
        if "generation_tries" not in existing:
            stmts.append(
                "ALTER TABLE practice_bank_questions ADD COLUMN generation_tries INT DEFAULT 0"
            )
        if stmts:
            with engine.begin() as conn:
                for stmt in stmts:
                    conn.execute(text(stmt))
                # keep defaults consistent for SQLite older rows
                if is_sqlite and "llm_explanation" not in existing:
                    conn.execute(text("UPDATE practice_bank_questions SET llm_explanation = '' WHERE llm_explanation IS NULL"))
                if "llm_model" not in existing:
                    conn.execute(text("UPDATE practice_bank_questions SET llm_model = '' WHERE llm_model IS NULL"))
                if "generation_status" not in existing:
                    conn.execute(text("UPDATE practice_bank_questions SET generation_status = 'ready' WHERE generation_status IS NULL OR generation_status = ''"))
                if "generation_error" not in existing:
                    conn.execute(text("UPDATE practice_bank_questions SET generation_error = '' WHERE generation_error IS NULL"))

    if "practice_questions" in inspector.get_table_names():
        existing = {col["name"] for col in inspector.get_columns("practice_questions")}
        if "bank_question_id_fk" not in existing:
            stmt = (
                "ALTER TABLE practice_questions ADD COLUMN bank_question_id_fk INTEGER"
                if is_sqlite
                else "ALTER TABLE practice_questions ADD COLUMN bank_question_id_fk INT NULL"
            )
            with engine.begin() as conn:
                conn.execute(text(stmt))

    if "practice_sessions" in inspector.get_table_names():
        existing = {col["name"] for col in inspector.get_columns("practice_sessions")}
        stmts = []
        if "training_report_json" not in existing:
            stmts.append(
                "ALTER TABLE practice_sessions ADD COLUMN training_report_json TEXT DEFAULT ''"
                if is_sqlite
                else "ALTER TABLE practice_sessions ADD COLUMN training_report_json TEXT"
            )
        if "training_advice" not in existing:
            stmts.append(
                "ALTER TABLE practice_sessions ADD COLUMN training_advice TEXT DEFAULT ''"
                if is_sqlite
                else "ALTER TABLE practice_sessions ADD COLUMN training_advice TEXT"
            )
        if "training_advice_model" not in existing:
            stmts.append(
                "ALTER TABLE practice_sessions ADD COLUMN training_advice_model VARCHAR(128) DEFAULT ''"
            )
        if "training_advice_generated_at" not in existing:
            stmts.append(
                "ALTER TABLE practice_sessions ADD COLUMN training_advice_generated_at DATETIME"
                if is_sqlite
                else "ALTER TABLE practice_sessions ADD COLUMN training_advice_generated_at DATETIME NULL"
            )
        if stmts:
            with engine.begin() as conn:
                for stmt in stmts:
                    conn.execute(text(stmt))
                if is_sqlite and "training_report_json" not in existing:
                    conn.execute(text("UPDATE practice_sessions SET training_report_json = '' WHERE training_report_json IS NULL"))
                if is_sqlite and "training_advice" not in existing:
                    conn.execute(text("UPDATE practice_sessions SET training_advice = '' WHERE training_advice IS NULL"))
                if "training_advice_model" not in existing:
                    conn.execute(text("UPDATE practice_sessions SET training_advice_model = '' WHERE training_advice_model IS NULL"))


def init_db(app: Flask) -> None:
    global _SessionLocal
    mysql_uri = settings.sqlalchemy_database_uri
    engine = create_engine(mysql_uri, pool_pre_ping=True, pool_recycle=1800)
    db_backend = "mysql"
    try:
        with engine.connect() as conn:
            conn.exec_driver_sql("SELECT 1")
        logger.info(
            "Using database: MySQL | host=%s port=%s db=%s (user_accounts 等表在此库中)",
            settings.mysql_host,
            settings.mysql_port,
            settings.mysql_db,
        )
    except Exception as e:
        if not settings.db_fallback_to_sqlite:
            logger.exception("DB: MySQL connection failed and fallback disabled: %s", str(e))
            raise
        sqlite_uri = settings.sqlite_database_uri
        logger.warning(
            "DB: MySQL 连接失败，已回退到 SQLite。若需在 MySQL(fu_chuang) 中看到用户数据，请检查 MYSQL_* 配置后重启。%s",
            str(e),
        )
        engine = create_engine(sqlite_uri, pool_pre_ping=True)
        db_backend = "sqlite"
        with engine.connect() as conn:
            conn.exec_driver_sql("SELECT 1")
        logger.info("Using database: SQLite (fallback) | path=%s —— 用户数据存在本地文件，不在 MySQL 的 user_accounts 表中", settings.sqlite_db_path)
    if settings.auto_create_tables:
        logger.info("DB: AUTO_CREATE_TABLES=1 -> creating missing tables (create_all), backend=%s", db_backend)
        Base.metadata.create_all(bind=engine)
        try:
            _ensure_compatible_schema(engine)
            _ensure_user_accounts_admin_columns(engine)
            _ensure_content_columns(engine)
            _ensure_practice_columns(engine)
        except Exception as e:
            logger.warning("DB: optional schema auto-upgrade skipped (%s)", str(e))
    else:
        logger.info("DB: AUTO_CREATE_TABLES=0 -> skip create_all (use existing tables), backend=%s", db_backend)
    _SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    @app.before_request
    def _open_session():
        g.db = _SessionLocal()

    @app.teardown_request
    def _close_session(exc):
        db = getattr(g, "db", None)
        if db is not None:
            if exc:
                db.rollback()
            db.close()


def get_db():
    from flask import g as _g

    return _g.db


def create_script_session():
    """
    供 CLI 脚本使用：在 create_app() 初始化数据库之后调用。
    返回新的 Session，调用方负责 commit / rollback / close。
    """
    if _SessionLocal is None:
        raise RuntimeError("Database not initialized. Call create_app() before create_script_session().")
    return _SessionLocal()

