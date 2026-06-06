from __future__ import annotations

import threading
import time

from aliyunsdkcore.client import AcsClient
from aliyunsdkcore.request import CommonRequest

from ...core.config import settings


class AliyunSpeechTokenClient:
    def __init__(self) -> None:
        self._use_temp_token = bool(settings.aliyun_nls_temp_token)
        if self._use_temp_token:
            self._lock = threading.Lock()
            self._cached_token = ""
            self._cached_expire_at = 0
            self._client = None
            return
        if not settings.aliyun_access_key_id or not settings.aliyun_access_key_secret:
            raise RuntimeError(
                "Missing Aliyun NLS env vars: ALIYUN_ACCESS_KEY_ID / ALIYUN_ACCESS_KEY_SECRET"
            )
        if not settings.aliyun_nls_app_key:
            raise RuntimeError("Missing Aliyun NLS app key: ALIYUN_NLS_APP_KEY")
        self._lock = threading.Lock()
        self._cached_token: str = ""
        self._cached_expire_at: int = 0
        self._client = AcsClient(
            settings.aliyun_access_key_id,
            settings.aliyun_access_key_secret,
            settings.aliyun_nls_region_id,
        )

    def get_token_bundle(self, *, force_refresh: bool = False) -> dict:
        if self._use_temp_token:
            return self._build_bundle(settings.aliyun_nls_temp_token, int(time.time()) + 24 * 3600)
        now = int(time.time())
        with self._lock:
            if not force_refresh and self._cached_token and now < self._cached_expire_at - 60:
                return self._build_bundle(self._cached_token, self._cached_expire_at)

            request = CommonRequest()
            request.set_method("POST")
            request.set_domain(settings.aliyun_nls_meta_domain)
            request.set_version(settings.aliyun_nls_api_version)
            request.set_action_name("CreateToken")

            raw = self._client.do_action_with_exception(request)
            payload = raw.decode("utf-8") if isinstance(raw, (bytes, bytearray)) else str(raw)

            import json

            data = json.loads(payload or "{}")
            token_block = data.get("Token") or {}
            token = str(token_block.get("Id") or "").strip()
            expire_at = int(token_block.get("ExpireTime") or 0)
            if not token or not expire_at:
                raise RuntimeError("Aliyun CreateToken returned an empty token.")

            self._cached_token = token
            self._cached_expire_at = expire_at
            return self._build_bundle(token, expire_at)

    def _build_bundle(self, token: str, expire_at: int) -> dict:
        return {
            "token": token,
            "expire_at": expire_at,
            "app_key": settings.aliyun_nls_app_key,
            "ws_url": settings.aliyun_nls_ws_url,
        }
