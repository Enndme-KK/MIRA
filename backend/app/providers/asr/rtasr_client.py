from __future__ import annotations

import base64
import hashlib
import hmac
import json
import logging
import time
import urllib.parse
from dataclasses import dataclass

from websocket import create_connection, WebSocketException

from ...core.config import settings

logger = logging.getLogger("asr")


FIXED_PARAMS = {"lang": "cn"}


@dataclass(frozen=True)
class AsrResult:
    full_text: str
    word_list: list[dict]


class RTASRClient:
    def __init__(self) -> None:
        if not settings.rtasr_app_id or not settings.rtasr_api_key:
            raise RuntimeError("Missing RTASR env vars (RTASR_APP_ID / RTASR_API_KEY)")
        self.app_id = settings.rtasr_app_id
        self.api_key = settings.rtasr_api_key
        self.base_ws_url = settings.rtasr_base_ws_url

    def _ts(self) -> str:
        return str(int(time.time()))

    def _generate_auth_params(self) -> dict:
        ts = self._ts()
        base_string = f"{self.app_id}{ts}"
        md5_digest = hashlib.md5(base_string.encode("utf-8")).hexdigest()
        signa = base64.b64encode(
            hmac.new(self.api_key.encode("utf-8"), md5_digest.encode("utf-8"), hashlib.sha1).digest()
        ).decode("utf-8")
        auth_params = {
            "appid": self.app_id,
            "ts": ts,
            "signa": signa,
            **FIXED_PARAMS,
        }
        return auth_params

    def recognize_pcm16le_16k(self, pcm_bytes: bytes) -> AsrResult:
        """
        Stream raw PCM16LE mono 16kHz into RTASR and parse word-level timestamps.
        Frame size matches my_work: 1280 bytes per 40ms.
        """
        params = self._generate_auth_params()
        ws_url = f"{self.base_ws_url}?{urllib.parse.urlencode(params)}"
        session_id = None
        full_text = ""
        word_list: list[dict] = []

        logger.info("RTASR: connecting...")
        try:
            ws = create_connection(ws_url, timeout=15, enable_multithread=True)
        except Exception as e:
            raise RuntimeError(f"RTASR connect failed: {str(e)}") from e

        try:
            # allow server to get ready
            time.sleep(0.8)

            frame_size = 1280
            for i in range(0, len(pcm_bytes), frame_size):
                frame = pcm_bytes[i : i + frame_size]
                if not frame:
                    break
                ws.send_binary(frame)
                time.sleep(0.04)

            end_msg = {"end": True}
            if session_id:
                end_msg["sessionId"] = session_id
            ws.send(json.dumps(end_msg, ensure_ascii=False))

            # receive until socket closes or idle timeout
            idle_start = time.time()
            while True:
                try:
                    msg = ws.recv()
                except WebSocketException:
                    break
                if not msg:
                    break

                idle_start = time.time()
                if isinstance(msg, str):
                    try:
                        msg_json = json.loads(msg)
                    except Exception:
                        continue

                    action = msg_json.get("action")
                    if action == "started":
                        session_id = msg_json.get("sid")
                        continue

                    if action == "error":
                        code = str(msg_json.get("code") or "")
                        desc = str(msg_json.get("desc") or "RTASR error")
                        raise RuntimeError(f"RTASR error {code}: {desc}")

                    if action == "result":
                        data_field = msg_json.get("data") or ""
                        if isinstance(data_field, str):
                            try:
                                data_field = json.loads(data_field)
                            except Exception:
                                data_field = {}
                        st = ((data_field.get("cn") or {}).get("st")) or {}
                        is_final = st.get("type") == "0"
                        if not is_final:
                            continue

                        sentence_text = ""
                        structured_words: list[dict] = []
                        rt_list = st.get("rt", []) or []
                        for rt in rt_list:
                            for ws_item in rt.get("ws", []) or []:
                                for cw in ws_item.get("cw", []) or []:
                                    word = cw.get("w", "")
                                    sentence_text += word
                                    wb_time_ms = st.get("bg", 0) + cw.get("wb", 0) * 10
                                    we_time_ms = st.get("bg", 0) + cw.get("we", 0) * 10
                                    structured_words.append(
                                        {
                                            "word": word,
                                            "start": wb_time_ms / 1000.0,
                                            "end": we_time_ms / 1000.0,
                                        }
                                    )

                        full_text += sentence_text
                        word_list.extend(structured_words)

                # idle stop (no more messages)
                if time.time() - idle_start > 2.0:
                    break

        finally:
            try:
                ws.close()
            except Exception:
                pass

        return AsrResult(full_text=full_text, word_list=word_list)

