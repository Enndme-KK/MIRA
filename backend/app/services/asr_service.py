from __future__ import annotations

import base64
import logging

from .evaluation.fluency_service import FluencyService
from ..providers.asr.aliyun_asr_client import AliyunSpeechTokenClient
from ..providers.asr.rtasr_client import RTASRClient

logger = logging.getLogger("asr")


class AsrService:
    def __init__(self) -> None:
        self._client = None
        self._aliyun_client = None
        self._fluency = None
        logger.info("AsrService initialized")

    def transcribe_and_score(self, *, pcm16le_base64: str, pause_threshold: float = 1.4) -> dict:
        if self._client is None:
            self._client = RTASRClient()
        if self._fluency is None:
            self._fluency = FluencyService()
        pcm = base64.b64decode(pcm16le_base64)
        logger.info("RTASR: audio bytes=%s", len(pcm))
        asr = self._client.recognize_pcm16le_16k(pcm)
        flu = self._fluency.score(word_list=asr.word_list, pause_threshold=pause_threshold)
        return {
            "full_text": asr.full_text,
            "word_list": asr.word_list,
            "fluency": {
                "total_score": flu.total_score,
                "net_wpm": flu.net_wpm,
                "speed_score": flu.speed_score,
                "fluency_score": flu.fluency_score,
                "filler_count": flu.filler_count,
                "detected_fillers": flu.detected_fillers,
                "pause_count": flu.pause_count,
                "evaluation": flu.evaluation,
            },
        }

    def get_aliyun_realtime_credentials(self) -> dict:
        if self._aliyun_client is None:
            self._aliyun_client = AliyunSpeechTokenClient()
        return self._aliyun_client.get_token_bundle()

