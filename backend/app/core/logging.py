from __future__ import annotations

import logging
import os


_KEY_SUCCESS_PHRASES = [
    "数字人：启动成功",
    "avatar status: started",
    "RAG: loaded OK",
    "DB: MySQL connection OK",
    "DB: SQLite fallback",
    "Using database:",
    "Registered user:",
    "情绪模型加载成功",
    "语言表达力评分模型加载成功",
    "语言模型已就绪",
    "语言模型初始化成功",
    "情绪识别模型加载成功",
]

_NOISY_WERKZEUG_PATTERNS = [
    "Bad request version",
    "Bad request syntax",
]


class _QuietFilter(logging.Filter):
    """Only pass through WARNING+ and whitelisted INFO messages."""

    def filter(self, record: logging.LogRecord) -> bool:
        msg = record.getMessage()
        if record.name == "werkzeug" and any(pattern in msg for pattern in _NOISY_WERKZEUG_PATTERNS):
            return False
        if record.levelno >= logging.WARNING:
            return True
        return any(phrase in msg for phrase in _KEY_SUCCESS_PHRASES)


class _StartupDedupFilter(logging.Filter):
    """
    Deduplicate repeated startup success logs in the same process.
    """

    def __init__(self) -> None:
        super().__init__()
        self._seen: set[str] = set()

    def filter(self, record: logging.LogRecord) -> bool:
        if record.levelno >= logging.WARNING:
            return True
        msg = record.getMessage()
        if not any(phrase in msg for phrase in _KEY_SUCCESS_PHRASES):
            return True

        # Normalize dynamic values to reduce noisy duplicates.
        normalized = (
            msg.replace("\r", " ")
            .replace("\n", " ")
            .replace("  ", " ")
            .strip()
        )
        if normalized in self._seen:
            return False
        self._seen.add(normalized)
        return True


def configure_logging() -> None:
    quiet = (os.getenv("QUIET_LOGS", "1") or "1") == "1"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    root = logging.getLogger()
    root.setLevel(logging.INFO)

    # Silence noisy third-party libraries
    for name in [
        "sentence_transformers",
        "transformers",
        "faiss",
        "faiss.loader",
        "urllib3",
        "httpx",
        "openai",
        "werkzeug",
        "mediapipe",
        "ultralytics",
    ]:
        logging.getLogger(name).setLevel(logging.ERROR)

    if quiet:
        for handler in root.handlers:
            handler.addFilter(_QuietFilter())
            handler.addFilter(_StartupDedupFilter())

