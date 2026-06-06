from __future__ import annotations

import logging
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import cv2
import numpy as np
from ...core.path_utils import windows_ascii_dir_alias, windows_short_path

logger = logging.getLogger("emotion-model")

_HERE = Path(__file__).resolve().parent
_PROJECT_ROOT = _HERE.parents[3]  # .../服创

_SEARCH_DIRS = [
    _PROJECT_ROOT / "my_work" / "emotion_recognition" / "models",
    _HERE / "models",
]

_FACE_NAMES = ["blaze_face_short_range.tflite", "blaze_face_short_range.tf"]
_YOLO_NAME = "yolo26m.pt"


def _find_file(names: list[str]) -> Optional[Path]:
    for d in _SEARCH_DIRS:
        for n in names:
            p = d / n
            if p.is_file():
                return p
    return None


FACE_MODEL_PATH = _find_file(_FACE_NAMES)
YOLO_MODEL_PATH = _find_file([_YOLO_NAME])


def _has_non_ascii(s: str) -> bool:
    try:
        s.encode("ascii")
        return False
    except Exception:
        return True


def _windows_compatible_path(path: Path, *, alias_name: str) -> Path:
    """
    Convert model path to a Windows-compatible ASCII path when needed.
    This avoids native libs failing to open non-ASCII paths.
    """
    p = path
    if os.name == "nt":
        dir_alias = windows_ascii_dir_alias(p.parent, alias_name=alias_name)
        p = Path(dir_alias) / p.name
        p = Path(windows_short_path(p))
    return p


def _resolve_summary() -> str:
    search_dirs = ", ".join(str(d) for d in _SEARCH_DIRS)
    face = str(FACE_MODEL_PATH) if FACE_MODEL_PATH else "NOT_FOUND"
    yolo = str(YOLO_MODEL_PATH) if YOLO_MODEL_PATH else "NOT_FOUND"
    return f"搜索目录=[{search_dirs}] | face={face} | yolo={yolo}"


@dataclass
class EmotionPrediction:
    label: str
    confidence: float


class EmotionModel:
    """
    基于 @my_work/emotion_recognition/facial_emotion_recognition.py
    抽取出的推理模型封装，用于对单帧图像做表情分类。
    """

    def __init__(self) -> None:
        missing: list[str] = []
        if FACE_MODEL_PATH is None:
            missing.append(
                f"人脸检测模型 ({' / '.join(_FACE_NAMES)}) — 搜索路径: "
                + ", ".join(str(d) for d in _SEARCH_DIRS)
            )
        if YOLO_MODEL_PATH is None:
            missing.append(
                f"情绪分类模型 ({_YOLO_NAME}) — 搜索路径: "
                + ", ".join(str(d) for d in _SEARCH_DIRS)
            )
        if missing:
            msg = "评分：缺少模型文件，请将以下文件放到对应目录:\n  " + "\n  ".join(missing)
            raise FileNotFoundError(msg)

        face_model_path = _windows_compatible_path(FACE_MODEL_PATH, alias_name="emotion_models_ascii")
        yolo_model_path = _windows_compatible_path(YOLO_MODEL_PATH, alias_name="emotion_models_ascii")

        logger.info(
            "评分：情绪模型文件命中 - %s | 兼容路径 face=%s | yolo=%s",
            _resolve_summary(),
            face_model_path,
            yolo_model_path,
        )

        from mediapipe import Image as MpImage, ImageFormat  # type: ignore[import]
        from mediapipe.tasks import python  # type: ignore[import]
        from mediapipe.tasks.python import vision  # type: ignore[import]
        from ultralytics import YOLO  # type: ignore[import]

        self._MpImage = MpImage
        self._ImageFormat = ImageFormat

        base_options = python.BaseOptions(model_asset_path=str(face_model_path))
        options = vision.FaceDetectorOptions(base_options=base_options, min_detection_confidence=0.5)
        self._detector = vision.FaceDetector.create_from_options(options)

        self._yolo = YOLO(str(yolo_model_path))
        logger.info("评分：情绪模型加载成功")

    def predict(self, frame_bgr: np.ndarray) -> Optional[EmotionPrediction]:
        if frame_bgr is None or frame_bgr.size == 0:
            return None

        image_rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
        mp_image = self._MpImage(image_format=self._ImageFormat.SRGB, data=image_rgb)
        detection_result = self._detector.detect(mp_image)

        if not detection_result.detections:
            return None

        detection = detection_result.detections[0]
        bbox = detection.bounding_box
        ih, iw, _ = frame_bgr.shape
        x, y, w, h = bbox.origin_x, bbox.origin_y, bbox.width, bbox.height

        pad_x, pad_y = int(w * 0.1), int(h * 0.1)
        x1, y1 = max(0, x - pad_x), max(0, y - pad_y)
        x2, y2 = min(iw, x + w + pad_x), min(ih, y + h + pad_y)

        face_crop = frame_bgr[y1:y2, x1:x2]
        if face_crop.size == 0:
            return None

        face_resized = cv2.resize(face_crop, (48, 48))

        results = self._yolo(face_resized, verbose=False)
        if not results:
            return None

        result = results[0]
        if not hasattr(result, "probs") or result.probs is None:
            return None

        top1_index = int(result.probs.top1)
        confidence = float(result.probs.top1conf)
        class_name = result.names.get(top1_index, "unknown")

        return EmotionPrediction(label=class_name, confidence=confidence)


_singleton: Optional[EmotionModel] = None
_init_failed: bool = False


def get_emotion_model() -> Optional[EmotionModel]:
    global _singleton, _init_failed
    if _init_failed:
        return None
    if _singleton is None:
        try:
            _singleton = EmotionModel()
        except Exception:
            _init_failed = True
            raise
    return _singleton

