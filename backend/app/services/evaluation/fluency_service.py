from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import logging

logger = logging.getLogger("fluency")


@dataclass(frozen=True)
class FluencyChunk:
    text: str
    start: float
    end: float


@dataclass(frozen=True)
class FluencyPause:
    duration: float
    after_text: str


@dataclass(frozen=True)
class FluencyReport:
    total_score: float
    net_wpm: float
    speed_score: float
    fluency_score: float
    filler_count: int
    detected_fillers: list[str]
    pause_count: int
    evaluation: str
    chunks: list[dict]
    pauses: list[dict]


class FluencyService:
    """
    Ported from @my_work/voice_recognition/main.py
    Input word_list format:
      [{ "word": str, "start": float(sec), "end": float(sec) }, ...]
    """

    def __init__(self) -> None:
        logger.info("评分：语言模型已就绪（@my_work/voice_recognition）")

    def analyze_fluency(self, word_list: list[dict], pause_threshold: float = 0.8) -> tuple[list[FluencyChunk], list[FluencyPause]]:
        if not word_list:
            return [], []

        valid_words = [w for w in word_list if str(w.get("word", "")).strip() != ""]
        if not valid_words:
            return [], []

        chunks: list[FluencyChunk] = []
        pauses: list[FluencyPause] = []

        current_text = str(valid_words[0]["word"])
        current_start = float(valid_words[0]["start"])
        current_end = float(valid_words[0]["end"])

        for i in range(1, len(valid_words)):
            w = valid_words[i]
            start = float(w["start"])
            end = float(w["end"])
            gap = start - current_end

            if gap > pause_threshold:
                chunks.append(FluencyChunk(text=current_text, start=current_start, end=current_end))
                pauses.append(FluencyPause(duration=gap, after_text=current_text[-6:]))
                current_text = str(w["word"])
                current_start = start
                current_end = end
            else:
                current_text += str(w["word"])
                current_end = end

        chunks.append(FluencyChunk(text=current_text, start=current_start, end=current_end))
        return chunks, pauses

    def calculate_expression_score(self, word_list: list[dict], chunks: list[FluencyChunk], pauses: list[FluencyPause]) -> dict[str, Any]:
        if not word_list or not chunks:
            return {"total_score": 0, "detail": "无有效音频输入"}

        chunk_scores_with_weight: list[tuple[float, int]] = []
        valid_chunk_wpms: list[float] = []

        for chunk in chunks:
            chunk_words = len(chunk.text)
            chunk_duration_sec = chunk.end - chunk.start
            if chunk_duration_sec > 0.5 and chunk_words >= 2:
                chunk_wpm = chunk_words / (chunk_duration_sec / 60.0)
                valid_chunk_wpms.append(chunk_wpm)

                if 190 <= chunk_wpm <= 240:
                    c_score = 60.0
                elif chunk_wpm < 190:
                    c_score = max(20.0, 60.0 - (190.0 - chunk_wpm) * 0.4)
                else:
                    c_score = max(20.0, 60.0 - (chunk_wpm - 240.0) * 0.3)

                chunk_scores_with_weight.append((c_score, chunk_words))

        if chunk_scores_with_weight:
            total_weighted_score = sum(score * weight for score, weight in chunk_scores_with_weight)
            total_weight = sum(weight for score, weight in chunk_scores_with_weight)
            speed_score = total_weighted_score / total_weight
            avg_net_wpm = sum(valid_chunk_wpms) / len(valid_chunk_wpms)
        else:
            speed_score = 20.0
            avg_net_wpm = 0.0

        filler_patterns = ["呃", "嗯", "啊", "那个", "然后就是", "就是说", "啥"]
        filler_count = 0
        detected_fillers: list[str] = []
        full_text = "".join(str(w.get("word", "")) for w in word_list)
        for filler in filler_patterns:
            count = full_text.count(filler)
            if count > 0:
                filler_count += count
                detected_fillers.append(f"'{filler}'(x{count})")

        pause_penalty = 0.0
        for p in pauses:
            if p.duration < 3:
                pause_penalty += 0
            elif 3 <= p.duration < 5:
                pause_penalty += 7
            else:
                pause_penalty += 10

        filler_penalty = min(15.0, float(filler_count) * 1.0)
        fluency_score = max(15.0, 40.0 - pause_penalty - filler_penalty)

        total_score = round(speed_score + fluency_score, 1)
        return {
            "total_score": total_score,
            "net_wpm": round(avg_net_wpm, 1),
            "speed_score": round(speed_score, 1),
            "fluency_score": round(fluency_score, 1),
            "filler_count": filler_count,
            "detected_fillers": detected_fillers,
            "pause_count": len(pauses),
            "evaluation": f"加权语速得分:{speed_score:.1f}/60, 流畅度得分:{fluency_score:.1f}/40 (包含卡顿扣分{pause_penalty:.1f}, 语气词扣分{filler_penalty:.1f})",
        }

    def score(self, *, word_list: list[dict], pause_threshold: float = 1.4) -> FluencyReport:
        chunks, pauses = self.analyze_fluency(word_list, pause_threshold=pause_threshold)
        report = self.calculate_expression_score(word_list, chunks, pauses)
        return FluencyReport(
            total_score=float(report.get("total_score", 0.0)),
            net_wpm=float(report.get("net_wpm", 0.0)),
            speed_score=float(report.get("speed_score", 0.0)),
            fluency_score=float(report.get("fluency_score", 0.0)),
            filler_count=int(report.get("filler_count", 0)),
            detected_fillers=list(report.get("detected_fillers", [])),
            pause_count=int(report.get("pause_count", 0)),
            evaluation=str(report.get("evaluation", "")),
            chunks=[{"text": c.text, "start": c.start, "end": c.end} for c in chunks],
            pauses=[{"duration": p.duration, "after_text": p.after_text} for p in pauses],
        )

    def score_from_text(self, *, text: str, duration_sec: float | None = None) -> FluencyReport:
        """
        No-ASR fallback (方案A): score from plain text (+ optional duration).
        - speed: estimated from duration or default 60s
        - pauses: estimated from punctuation count
        - fillers: counted from text
        """
        raw = (text or "").strip()
        if not raw:
            return FluencyReport(
                total_score=0.0,
                net_wpm=0.0,
                speed_score=0.0,
                fluency_score=0.0,
                filler_count=0,
                detected_fillers=[],
                pause_count=0,
                evaluation="无有效文本输入",
                chunks=[],
                pauses=[],
            )

        # estimate duration
        dur = float(duration_sec) if duration_sec and duration_sec > 1 else 60.0
        chars = len(raw)
        wpm = chars / (dur / 60.0) if dur > 0 else 0.0

        # speed score: same mapping as original (max 60, min 20)
        if 190 <= wpm <= 240:
            speed_score = 60.0
        elif wpm < 190:
            speed_score = max(20.0, 60.0 - (190.0 - wpm) * 0.4)
        else:
            speed_score = max(20.0, 60.0 - (wpm - 240.0) * 0.3)

        filler_patterns = ["呃", "嗯", "啊", "那个", "然后就是", "就是说", "啥"]
        filler_count = 0
        detected_fillers: list[str] = []
        for filler in filler_patterns:
            c = raw.count(filler)
            if c:
                filler_count += c
                detected_fillers.append(f"'{filler}'(x{c})")

        # punctuation-based pause estimate
        punctuations = ["，", "。", "；", "？", "！", ",", ".", ";", "?", "!"]
        pause_count = sum(raw.count(p) for p in punctuations)
        # treat every ~3 punctuations as a noticeable pause
        noticeable_pauses = max(0, pause_count // 3)
        pause_penalty = min(30.0, noticeable_pauses * 4.0)  # bounded penalty

        filler_penalty = min(15.0, float(filler_count))
        fluency_score = max(15.0, 40.0 - pause_penalty - filler_penalty)

        total_score = round(speed_score + fluency_score, 1)
        evaluation = (
            f"（文本估算）语速约 {wpm:.1f} 字/分钟，语速得分 {speed_score:.1f}/60；"
            f"流畅度得分 {fluency_score:.1f}/40（标点停顿估算扣分 {pause_penalty:.1f}，语气词扣分 {filler_penalty:.1f}）。"
        )
        return FluencyReport(
            total_score=total_score,
            net_wpm=round(wpm, 1),
            speed_score=round(speed_score, 1),
            fluency_score=round(fluency_score, 1),
            filler_count=filler_count,
            detected_fillers=detected_fillers,
            pause_count=int(noticeable_pauses),
            evaluation=evaluation,
            chunks=[{"text": raw, "start": 0.0, "end": float(dur)}],
            pauses=[],
        )

