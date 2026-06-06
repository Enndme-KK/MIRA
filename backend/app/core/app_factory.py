from __future__ import annotations

import logging
import os
import time

from flask import Flask, request
from flask_cors import CORS

from .config import settings
from .logging import configure_logging
from ..db.session import init_db
from ..api.routes.health import bp as health_bp
from ..api.routes.interview import bp as interview_bp
from ..api.routes.evaluation import bp as evaluation_bp
from ..api.routes.knowledge import bp as knowledge_bp
from ..api.routes.events import bp as events_bp
from ..api.routes.asr import bp as asr_bp
from ..api.routes.activity import bp as activity_bp
from ..api.routes.admin import bp as admin_bp
from ..api.routes.auth import bp as auth_bp
from ..api.routes.content import bp as content_bp
from ..api.routes.practice import bp as practice_bp
from ..api.routes.growth import bp as growth_bp
from ..services.rag.runtime import rag_runtime
from ..providers.llm.siliconflow import SiliconFlowClient
from ..services.evaluation.fluency_service import FluencyService
from ..services.evaluation.emotion_model import get_emotion_model
from ..core.auth import get_bearer_token, verify_access_token
from ..services.activity_tracker import bump_request_counter, record_authenticated_user
from ..services.admin_metrics_service import try_maybe_update_peak_throttled

app_logger = logging.getLogger("app")


def create_app(*, run_warmup: bool = True) -> Flask:
    configure_logging()
    logger = logging.getLogger("app")
    app = Flask(__name__)
    app.config["MONO_START"] = time.monotonic()

    @app.after_request
    def _log_errors(response):
        if response.status_code >= 400:
            app_logger.warning(
                "[%s] %s %s -> %d",
                request.method,
                request.path,
                request.query_string.decode("utf-8") or "",
                response.status_code,
            )
        return response
    app.config["ENV"] = settings.env
    app.config["SQLALCHEMY_DATABASE_URI"] = settings.sqlalchemy_database_uri

    _cors_origins = os.environ.get("CORS_ORIGINS", "*")
    CORS(app, resources={r"/api/*": {"origins": _cors_origins}})
    init_db(app)

    app.register_blueprint(health_bp, url_prefix="/api")
    app.register_blueprint(interview_bp, url_prefix="/api")
    app.register_blueprint(evaluation_bp, url_prefix="/api")
    app.register_blueprint(knowledge_bp, url_prefix="/api")
    app.register_blueprint(events_bp, url_prefix="/api")
    app.register_blueprint(asr_bp, url_prefix="/api")
    app.register_blueprint(auth_bp, url_prefix="/api")
    app.register_blueprint(content_bp, url_prefix="/api")
    app.register_blueprint(practice_bp, url_prefix="/api")
    app.register_blueprint(growth_bp, url_prefix="/api")
    app.register_blueprint(activity_bp, url_prefix="/api")
    app.register_blueprint(admin_bp, url_prefix="/api")

    @app.before_request
    def _api_activity_pre():
        if not request.path.startswith("/api"):
            return
        bump_request_counter()
        uid = verify_access_token(get_bearer_token())
        if uid is not None:
            record_authenticated_user(int(uid))

    @app.after_request
    def _api_activity_post(response):
        if request.path.startswith("/api"):
            try:
                from flask import g

                db = getattr(g, "db", None)
                if db is not None:
                    try_maybe_update_peak_throttled(db)
            except Exception:
                pass
        return response

    if run_warmup:
        # Warm-up logs (visible in terminal)
        try:
            rag_runtime.ensure_loaded(log=True)
        except Exception as e:
            if settings.rag_optional:
                logger.warning(
                    "RAG: not ready yet (%s). You can build it by running: python interview_robot/build_db.py",
                    str(e),
                )
            else:
                raise
        try:
            # Construct client to validate env + log config; no paid request.
            SiliconFlowClient()
        except Exception as e:
            logger.warning("LLM: not ready yet (%s). Did you create backend/.env (not .env.example)?", str(e))

        # Warm-up evaluation pipelines (@my_work models / rules)
        try:
            FluencyService()
            logger.info("评分：语言表达力评分模型加载成功")
        except Exception as e:
            logger.warning("评分：语言表达力评分模型初始化失败 (%s)", str(e))

        try:
            model = get_emotion_model()
            if model is not None:
                logger.info("评分：情绪识别模型加载成功")
        except FileNotFoundError as e:
            logger.warning(str(e))
        except Exception as e:
            msg = str(e)
            if "Unable to open file at" in msg:
                logger.warning(
                    "评分：情绪识别模型初始化失败（底层库无法读取模型文件，可能是 Windows 中文路径问题）。%s",
                    msg,
                )
            else:
                logger.warning("评分：情绪识别模型初始化失败 (%s)", msg)

    return app

