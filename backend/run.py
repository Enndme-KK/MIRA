from __future__ import annotations

import os
from pathlib import Path

# 屏蔽 TensorFlow / TFLite C++ 层的底层日志（INFO、WARNING 级别的 XNNPACK / feedback_manager 等输出）
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")
os.environ.setdefault("GLOG_minloglevel", "3")

from dotenv import load_dotenv

load_dotenv(dotenv_path=Path(__file__).with_name(".env"), override=True)

from app import create_app  # noqa: E402
from app.core.config import settings  # noqa: E402


def _should_run_warmup() -> bool:
    # In debug mode, Werkzeug reloader starts parent + child processes.
    # Run warm-up only in the child process to avoid duplicate startup logs.
    debug = settings.env != "production"
    if not debug:
        return True
    return os.environ.get("WERKZEUG_RUN_MAIN") == "true"


app = create_app(run_warmup=_should_run_warmup())


if __name__ == "__main__":
    app.run(host=settings.host, port=settings.port, debug=settings.env != "production")

