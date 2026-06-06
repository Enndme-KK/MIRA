from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


def _env(key: str, default: str | None = None) -> str | None:
    val = os.getenv(key)
    return val if val is not None and val != "" else default


@dataclass(frozen=True)
class Settings:
    # server
    env: str = _env("FLASK_ENV", "development") or "development"
    host: str = _env("BACKEND_HOST", "0.0.0.0") or "0.0.0.0"
    port: int = int(_env("BACKEND_PORT", "8000") or "8000")
    auth_secret_key: str = _env("AUTH_SECRET_KEY", "mira-dev-secret-change-me") or "mira-dev-secret-change-me"
    auth_token_ttl_sec: int = int(_env("AUTH_TOKEN_TTL_SEC", "604800") or "604800")

    # admin / activity metrics
    activity_ttl_sec: int = int(_env("ACTIVITY_TTL_SEC", "120") or "120")
    admin_events_retention: int = int(_env("ADMIN_EVENTS_RETENTION", "500") or "500")
    # 监管台并发环图「/ N 参考上限」：按部署规模配置（去重登录用户、activity 窗口内），非硬编码 10
    admin_concurrent_ring_cap: int = int(_env("ADMIN_CONCURRENT_RING_CAP", "500") or "500")

    # mysql (defaults tuned for XAMPP)
    mysql_host: str = _env("MYSQL_HOST", "127.0.0.1") or "127.0.0.1"
    mysql_port: int = int(_env("MYSQL_PORT", "3306") or "3306")
    mysql_user: str = _env("MYSQL_USER", "root") or "root"
    mysql_password: str = _env("MYSQL_PASSWORD", "") or ""
    mysql_db: str = _env("MYSQL_DB", "fu_chuang") or "fu_chuang"

    # If you already created tables manually, set AUTO_CREATE_TABLES=0
    auto_create_tables: bool = (_env("AUTO_CREATE_TABLES", "1") or "1") == "1"
    # If MySQL is unavailable in local dev, allow fallback to SQLite.
    db_fallback_to_sqlite: bool = (_env("DB_FALLBACK_TO_SQLITE", "1") or "1") == "1"
    sqlite_db_path: str = _env("SQLITE_DB_PATH", "data/dev.db") or "data/dev.db"

    # llm
    siliconflow_api_key: str = _env("SILICONFLOW_API_KEY", "") or ""
    siliconflow_base_url: str = (
        _env("SILICONFLOW_BASE_URL", "https://api.siliconflow.cn/v1")
        or "https://api.siliconflow.cn/v1"
    )
    siliconflow_model: str = _env("SILICONFLOW_MODEL", "deepseek-ai/DeepSeek-V3.2") or "deepseek-ai/DeepSeek-V3.2"

    # chunfeng (OpenAI-compatible)
    chunfeng_api_key: str = _env("CHUNFENG_API_KEY", "") or ""
    chunfeng_base_url: str = _env("CHUNFENG_BASE_URL", "https://chunfeng.mentalout.top/v1") or "https://chunfeng.mentalout.top/v1"
    chunfeng_model: str = _env("CHUNFENG_MODEL", "gpt-5.4") or "gpt-5.4"

    # rag
    rag_index_path: str = _env("RAG_INDEX_PATH", "../interview_robot/faiss_index_nested") or "../interview_robot/faiss_index_nested"
    rag_embeddings_model_path: str = _env(
        "RAG_EMBEDDINGS_MODEL_PATH", "../interview_robot/model/text2vec-base-chinese"
    ) or "../interview_robot/model/text2vec-base-chinese"
    rag_notes_dir: str = _env("RAG_NOTES_DIR", "../interview_robot/notes") or "../interview_robot/notes"
    rag_optional: bool = (_env("RAG_OPTIONAL", "1") or "1") == "1"

    # practice
    # 默认关闭“答题后调用大模型补充解析”，避免提交卡顿；需要时可在 .env 里显式开启。
    practice_use_llm_analysis: bool = (_env("PRACTICE_USE_LLM_ANALYSIS", "0") or "0") == "1"

    # RTASR
    rtasr_app_id: str = _env("RTASR_APP_ID", "") or ""
    rtasr_api_key: str = _env("RTASR_API_KEY", "") or ""
    rtasr_base_ws_url: str = _env(
        "RTASR_BASE_WS_URL", "wss://rtasr.xfyun.cn/v1/ws"
    ) or "wss://rtasr.xfyun.cn/v1/ws"

    # Aliyun NLS realtime ASR
    aliyun_access_key_id: str = _env("ALIYUN_ACCESS_KEY_ID", "") or ""
    aliyun_access_key_secret: str = _env("ALIYUN_ACCESS_KEY_SECRET", "") or ""
    aliyun_nls_app_key: str = _env("ALIYUN_NLS_APP_KEY", "") or ""
    aliyun_nls_region_id: str = _env("ALIYUN_NLS_REGION_ID", "cn-shanghai") or "cn-shanghai"
    aliyun_nls_meta_domain: str = _env(
        "ALIYUN_NLS_META_DOMAIN", "nls-meta.cn-shanghai.aliyuncs.com"
    ) or "nls-meta.cn-shanghai.aliyuncs.com"
    aliyun_nls_api_version: str = _env("ALIYUN_NLS_API_VERSION", "2019-02-28") or "2019-02-28"
    aliyun_nls_ws_url: str = _env(
        "ALIYUN_NLS_WS_URL", "wss://nls-gateway-cn-shanghai.aliyuncs.com/ws/v1"
    ) or "wss://nls-gateway-cn-shanghai.aliyuncs.com/ws/v1"
    aliyun_nls_temp_token: str = _env("ALIYUN_NLS_TEMP_TOKEN", "") or ""

    @property
    def sqlalchemy_database_uri(self) -> str:
        # mysql+pymysql://user:pass@host:port/db?charset=utf8mb4
        return (
            f"mysql+pymysql://{self.mysql_user}:{self.mysql_password}"
            f"@{self.mysql_host}:{self.mysql_port}/{self.mysql_db}?charset=utf8mb4"
        )

    @property
    def sqlite_database_uri(self) -> str:
        sqlite_path = self.resolve_path(self.sqlite_db_path)
        sqlite_path.parent.mkdir(parents=True, exist_ok=True)
        return f"sqlite:///{sqlite_path.as_posix()}"

    def resolve_path(self, maybe_relative: str) -> Path:
        p = Path(maybe_relative)
        if p.is_absolute():
            return p
        # backend/app/core -> backend/
        base = Path(__file__).resolve().parents[2]
        return (base / p).resolve()


settings = Settings()

