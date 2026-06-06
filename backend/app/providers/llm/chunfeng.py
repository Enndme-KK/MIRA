from __future__ import annotations

import os
import time
import logging
from dataclasses import dataclass

from openai import OpenAI

from ...core.config import settings

logger = logging.getLogger("llm")


@dataclass(frozen=True)
class LlmReply:
    content: str
    model: str


class ChunfengClient:
    """
    OpenAI-compatible client for Chunfeng gateway.
    Used ONLY for practice training advice generation.
    """

    def __init__(self) -> None:
        if not settings.chunfeng_api_key:
            raise RuntimeError("Missing CHUNFENG_API_KEY. Please set it in backend/.env (not committed).")
        self._client = OpenAI(
            api_key=settings.chunfeng_api_key,
            base_url=settings.chunfeng_base_url,
            timeout=float(os.getenv("CHUNFENG_TIMEOUT_SEC") or "120"),
        )
        logger.info("LLM: Chunfeng ready base_url=%s model=%s", settings.chunfeng_base_url, settings.chunfeng_model)

    def chat(
        self,
        *,
        messages: list[dict],
        temperature: float = 0.2,
        model: str | None = None,
    ) -> LlmReply:
        max_retries = int(os.getenv("CHUNFENG_MAX_RETRIES") or "1")
        base_sleep = float(os.getenv("CHUNFENG_RETRY_SLEEP_SEC") or "1.0")
        last_exc: Exception | None = None
        for attempt in range(max_retries + 1):
            try:
                logger.info(
                    "LLM: chunfeng chat request messages=%s temp=%s attempt=%s/%s",
                    len(messages),
                    temperature,
                    attempt + 1,
                    max_retries + 1,
                )
                resp = self._client.chat.completions.create(
                    model=(model or settings.chunfeng_model),
                    messages=messages,
                    temperature=temperature,
                )
                choice = resp.choices[0]
                return LlmReply(content=(choice.message.content or ""), model=resp.model)
            except Exception as e:
                last_exc = e
                if attempt >= max_retries:
                    break
                time.sleep(base_sleep * (2**attempt))
        raise last_exc or RuntimeError("Chunfeng LLM request failed")

