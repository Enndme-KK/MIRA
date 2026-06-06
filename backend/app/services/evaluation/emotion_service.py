from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class EmotionReport:
    score: float
    dominant: str
    distribution: dict
    stability: float
    notes: str


class EmotionService:
    """
    Lightweight scoring based on emotion label distribution.
    This avoids heavy CV deps on the backend and focuses on "评分准则".

    Input:
      counts: {label: count, ...}  OR  frames: [{label: "..."}...]
    """

    NEGATIVE_HINTS = ("angry", "sad", "fear", "disgust", "panic", "nervous", "tense", "stress")
    POSITIVE_HINTS = ("happy", "smile", "confident", "calm", "neutral", "focused")

    def score(self, *, counts: dict | None = None, frames: list[dict] | None = None) -> EmotionReport:
        if counts is None:
            counts = {}
        if frames:
            for f in frames:
                lab = str(f.get("label", "")).strip()
                if not lab:
                    continue
                counts[lab] = int(counts.get(lab, 0)) + 1

        total = sum(int(v) for v in counts.values()) if counts else 0
        if total <= 0:
            return EmotionReport(
                score=0.0,
                dominant="unknown",
                distribution={},
                stability=0.0,
                notes="无有效表情输入",
            )

        dist = {k: round(int(v) / total, 4) for k, v in counts.items()}
        dominant = max(dist.items(), key=lambda kv: kv[1])[0]

        # stability: 1 - normalized entropy (rough)
        import math

        probs = [p for p in dist.values() if p > 0]
        entropy = -sum(p * math.log(p + 1e-12) for p in probs)
        max_entropy = math.log(len(probs) + 1e-12)
        stability = 1.0 - (entropy / max_entropy if max_entropy > 0 else 0.0)
        stability = max(0.0, min(1.0, stability))

        neg = sum(p for k, p in dist.items() if any(h in k.lower() for h in self.NEGATIVE_HINTS))
        pos = sum(p for k, p in dist.items() if any(h in k.lower() for h in self.POSITIVE_HINTS))

        # score heuristic (0-100): stability weighted + positive ratio - negative ratio
        score = 60.0 * stability + 40.0 * pos - 30.0 * neg
        score = max(0.0, min(100.0, score))

        notes = f"dominant={dominant}, stability={stability:.2f}, pos={pos:.2f}, neg={neg:.2f}"
        return EmotionReport(
            score=round(score, 1),
            dominant=dominant,
            distribution=dist,
            stability=round(stability, 3),
            notes=notes,
        )

