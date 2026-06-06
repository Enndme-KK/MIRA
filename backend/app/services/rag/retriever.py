from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .runtime import rag_runtime


@dataclass(frozen=True)
class RetrievedChunk:
    content: str
    source: str | None = None


class RagRetriever:
    def __init__(self) -> None:
        self._retriever = rag_runtime.get_retriever()

    def query(self, query_text: str) -> list[RetrievedChunk]:
        docs: list[Any] = self._retriever.invoke(query_text)
        out: list[RetrievedChunk] = []
        for d in docs:
            meta = getattr(d, "metadata", {}) or {}
            out.append(
                RetrievedChunk(
                    content=getattr(d, "page_content", "") or "",
                    source=meta.get("source") or meta.get("file_path"),
                )
            )
        return out

