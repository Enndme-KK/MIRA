from __future__ import annotations

import logging
import threading
import time
from dataclasses import dataclass
from typing import Any

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from ...core.config import settings
from ...core.path_utils import windows_ascii_dir_alias, windows_short_path

logger = logging.getLogger("rag")


@dataclass
class RagRuntime:
    _lock: threading.Lock
    _db: Any | None = None
    _retriever: Any | None = None
    _embeddings: Any | None = None
    _loaded: bool = False
    _index_dir: str | None = None
    _model_path: str | None = None
    _doc_count: int | None = None

    def ensure_loaded(self, *, log: bool = False) -> None:
        if self._loaded:
            return
        with self._lock:
            if self._loaded:
                return
            index_dir = settings.resolve_path(settings.rag_index_path)
            model_path = settings.resolve_path(settings.rag_embeddings_model_path)
            faiss_file = index_dir / "index.faiss"
            pkl_file = index_dir / "index.pkl"

            if log:
                logger.info("RAG: loading FAISS index from %s", index_dir)
                logger.info("RAG: embeddings model path %s", model_path)
                logger.info("RAG: faiss load path (win short) %s", windows_short_path(index_dir))

            if not index_dir.exists():
                raise RuntimeError(
                    f"RAG index not found at {index_dir}. Build it with interview_robot/build_db.py first."
                )
            missing_files = [str(p) for p in (faiss_file, pkl_file) if not p.exists()]
            if missing_files:
                raise RuntimeError(
                    "RAG index files missing: "
                    + ", ".join(missing_files)
                    + ". Rebuild them with interview_robot/build_db.py first."
                )

            t0 = time.time()
            self._embeddings = HuggingFaceEmbeddings(
                model_name=str(model_path),
                model_kwargs={"device": "cpu"},
                encode_kwargs={"normalize_embeddings": True},
            )
            # FAISS on Windows may fail with non-ASCII paths.
            # Try (1) 8.3 short path, then (2) an ASCII-only junction alias.
            faiss_dir = windows_short_path(index_dir)
            faiss_dir = windows_ascii_dir_alias(faiss_dir, alias_name="rag_index_ascii")
            if log:
                logger.info("RAG: faiss load dir (final) %s", faiss_dir)
            self._db = FAISS.load_local(
                str(faiss_dir),
                self._embeddings,
                allow_dangerous_deserialization=True,
            )
            self._retriever = self._db.as_retriever(search_kwargs={"k": 3})
            self._loaded = True
            self._index_dir = str(index_dir)
            self._model_path = str(model_path)

            # best-effort size (FAISS index count)
            try:
                self._doc_count = int(getattr(self._db.index, "ntotal"))
            except Exception:
                self._doc_count = None

            if log:
                ms = int((time.time() - t0) * 1000)
                logger.info(
                    "RAG: loaded OK in %sms (vectors=%s)",
                    ms,
                    self._doc_count if self._doc_count is not None else "unknown",
                )

    def get_retriever(self):
        self.ensure_loaded()
        return self._retriever

    def get_db(self):
        self.ensure_loaded()
        return self._db

    def get_embeddings(self):
        self.ensure_loaded()
        return self._embeddings

    def status(self) -> dict:
        return {
            "loaded": self._loaded,
            "index_dir": self._index_dir,
            "embeddings_model_path": self._model_path,
            "vectors": self._doc_count,
        }


rag_runtime = RagRuntime(_lock=threading.Lock())

