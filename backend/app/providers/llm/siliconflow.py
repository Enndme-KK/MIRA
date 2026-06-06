from __future__ import annotations

from dataclasses import dataclass

import os
import time
from openai import OpenAI

from ...core.config import settings
import logging

logger = logging.getLogger("llm")


@dataclass(frozen=True)
class LlmReply:
    content: str
    model: str


class SiliconFlowClient:
    def __init__(self) -> None:
        if not settings.siliconflow_api_key:
            raise RuntimeError(
                "Missing SILICONFLOW_API_KEY. Please set it in backend/.env (not committed)."
            )
        self._client = OpenAI(
            api_key=settings.siliconflow_api_key,
            base_url=settings.siliconflow_base_url,
            timeout=float(os.getenv("SILICONFLOW_TIMEOUT_SEC") or "60"),
        )
        logger.info("LLM: SiliconFlow ready base_url=%s model=%s", settings.siliconflow_base_url, settings.siliconflow_model)

    def chat(
        self,
        *,
        messages: list[dict],
        temperature: float = 0.3,
        model: str | None = None,
    ) -> LlmReply:
        max_retries = int(os.getenv("SILICONFLOW_MAX_RETRIES") or "2")
        base_sleep = float(os.getenv("SILICONFLOW_RETRY_SLEEP_SEC") or "1.0")
        last_exc: Exception | None = None
        for attempt in range(max_retries + 1):
            try:
                logger.info(
                    "LLM: chat request messages=%s temp=%s attempt=%s/%s",
                    len(messages),
                    temperature,
                    attempt + 1,
                    max_retries + 1,
                )
                resp = self._client.chat.completions.create(
                    model=(model or settings.siliconflow_model),
                    messages=messages,
                    temperature=temperature,
                )
                choice = resp.choices[0]
                return LlmReply(content=(choice.message.content or ""), model=resp.model)
            except Exception as e:
                last_exc = e
                if attempt >= max_retries:
                    break
                # backoff
                time.sleep(base_sleep * (2**attempt))
        raise last_exc or RuntimeError("LLM request failed")

