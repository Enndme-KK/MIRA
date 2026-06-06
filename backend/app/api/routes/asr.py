from __future__ import annotations

import logging

from flask import Blueprint, jsonify, request

from ...services.asr_service import AsrService

bp = Blueprint("asr", __name__)
logger = logging.getLogger("asr")


@bp.post("/asr/rtasr")
def rtasr():
    payload = request.get_json(silent=True) or {}
    pcm16le_base64 = payload.get("pcm16le_base64") or ""
    pause_threshold = float(payload.get("pause_threshold") or 1.4)

    if not isinstance(pcm16le_base64, str) or not pcm16le_base64.strip():
        return jsonify({"error": "pcm16le_base64 is required"}), 400

    try:
        svc = AsrService()
        res = svc.transcribe_and_score(pcm16le_base64=pcm16le_base64, pause_threshold=pause_threshold)
        return jsonify(res)
    except RuntimeError as exc:
        msg = str(exc)
        logger.warning("RTASR route failed: %s", msg)
        if "Missing RTASR env vars" in msg:
            return jsonify({"error": "后端未配置 RTASR 鉴权参数，请先补齐 RTASR_APP_ID / RTASR_API_KEY。"}), 503
        if "10105" in msg:
            return jsonify({"error": "RTASR 鉴权失败或 IP 白名单未放行（10105），请检查 APPID、APIKey 和白名单配置。"}), 502
        if "10110" in msg:
            return jsonify({"error": "RTASR 服务未授权或时长/路数不足（10110），请到讯飞控制台确认服务授权状态。"}), 502
        if "10202" in msg:
            return jsonify({"error": "RTASR WebSocket 连接失败（10202），请检查网络或服务地址。"}), 502
        return jsonify({"error": msg or "语音识别服务暂不可用"}), 502
    except Exception as exc:
        logger.exception("RTASR route unexpected error")
        return jsonify({"error": f"语音识别服务异常：{str(exc) or 'unknown error'}"}), 500


@bp.get("/asr/aliyun/token")
def aliyun_realtime_token():
    try:
        svc = AsrService()
        res = svc.get_aliyun_realtime_credentials()
        return jsonify(res)
    except RuntimeError as exc:
        msg = str(exc)
        logger.warning("Aliyun realtime token route failed: %s", msg)
        if "Missing Aliyun NLS env vars" in msg:
            return jsonify({"error": "后端未配置阿里云 AccessKey，请先补齐 ALIYUN_ACCESS_KEY_ID / ALIYUN_ACCESS_KEY_SECRET。"}), 503
        if "Missing Aliyun NLS app key" in msg:
            return jsonify({"error": "后端未配置阿里云实时语音识别 AppKey，请先补齐 ALIYUN_NLS_APP_KEY。"}), 503
        return jsonify({"error": msg or "阿里云语音识别暂不可用"}), 502
    except Exception as exc:
        logger.exception("Aliyun realtime token route unexpected error")
        return jsonify({"error": f"阿里云语音识别服务异常：{str(exc) or 'unknown error'}"}), 500

