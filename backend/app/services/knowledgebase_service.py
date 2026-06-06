from __future__ import annotations

import logging
import os
import threading
from dataclasses import dataclass
from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    TextLoader,
)

from .rag.runtime import rag_runtime
from ..core.config import settings

logger = logging.getLogger("knowledge")

_write_lock = threading.Lock()


@dataclass(frozen=True)
class AddResult:
    added_chunks: int
    index_dir: str


class KnowledgeBaseService:
    def __init__(self) -> None:
        rag_runtime.ensure_loaded(log=True)

    def _load_docs(self, file_path: Path) -> list[Document]:
        ext = file_path.suffix.lower()
        if ext == ".pdf":
            loader = PyPDFLoader(str(file_path))
        elif ext in (".doc", ".docx"):
            loader = Docx2txtLoader(str(file_path))
        elif ext in (".md", ".txt", ".json"):
            loader = TextLoader(str(file_path), encoding="utf-8")
        else:
            raise ValueError(f"Unsupported file type: {ext}")

        return loader.load()

    def add_file(self, *, saved_file_path: str) -> AddResult:
        file_path = Path(saved_file_path)
        if not file_path.exists():
            raise ValueError("File not found")

        docs = self._load_docs(file_path)
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=80,
            separators=["\n## ", "\n### ", "\n\n", "\n", "。", " ", ""],
        )
        chunks = splitter.split_documents(docs)
        if not chunks:
            raise ValueError("No text extracted from file")

        index_dir = settings.resolve_path(settings.rag_index_path)
        db = rag_runtime.get_db()

        with _write_lock:
            logger.info("Knowledge: adding %s chunks into FAISS (%s)", len(chunks), index_dir)
            db.add_documents(chunks)
            db.save_local(str(index_dir))

            # keep runtime count updated (best-effort)
            try:
                rag_runtime._doc_count = int(getattr(db.index, "ntotal"))
            except Exception:
                pass

        return AddResult(added_chunks=len(chunks), index_dir=str(index_dir))

