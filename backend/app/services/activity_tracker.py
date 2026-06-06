from __future__ import annotations

import threading
import time
from collections import deque
from datetime import date, datetime, timezone

from ..core.config import settings

_lock = threading.Lock()
# user_id -> last activity unix ts (wall clock)
_last_seen: dict[int, float] = {}
# monotonic timestamps of API requests (for rpm window)
_request_ts: deque[float] = deque(maxlen=2000)
_mem_max_concurrent: int | None = None


def _ttl() -> float:
    return float(max(30, settings.activity_ttl_sec))


def record_authenticated_user(user_id: int) -> None:
    now = time.time()
    with _lock:
        _last_seen[int(user_id)] = now
        cutoff = now - _ttl()
        dead = [u for u, t in _last_seen.items() if t < cutoff]
        for u in dead:
            del _last_seen[u]


def bump_request_counter() -> None:
    with _lock:
        _request_ts.append(time.monotonic())


def current_concurrent_users() -> int:
    now = time.time()
    cutoff = now - _ttl()
    with _lock:
        dead = [u for u, t in _last_seen.items() if t < cutoff]
        for u in dead:
            del _last_seen[u]
        return len(_last_seen)


def requests_last_60s() -> int:
    now_m = time.monotonic()
    with _lock:
        while _request_ts and (now_m - _request_ts[0]) > 60.0:
            _request_ts.popleft()
        return len(_request_ts)


def utc_today() -> date:
    return datetime.now(timezone.utc).date()


def get_mem_max_concurrent() -> int | None:
    with _lock:
        return _mem_max_concurrent


def set_mem_max_concurrent(v: int) -> None:
    global _mem_max_concurrent
    with _lock:
        _mem_max_concurrent = v
