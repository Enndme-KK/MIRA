from __future__ import annotations

import logging
import os
import tempfile
from pathlib import Path

from flask import Blueprint, jsonify, request

from ...services.knowledgebase_service import KnowledgeBaseService
from ...services.rag.runtime import rag_runtime

logger = logging.getLogger("knowledge")

bp = Blueprint("knowledge", __name__)


@bp.get("/status")
def status():
    return jsonify(
        {
            "rag": rag_runtime.status(),
        }
    )


@bp.post("/knowledge/upload")
def upload():
    # multipart/form-data: file=<...>
    if "file" not in request.files:
        return jsonify({"error": "missing file"}), 400
    f = request.files["file"]
    if not f or not f.filename:
        return jsonify({"error": "empty filename"}), 400

    suffix = Path(f.filename).suffix.lower()
    if suffix not in (".pdf", ".doc", ".docx", ".md", ".txt", ".json"):
        return jsonify({"error": f"unsupported file type: {suffix}"}), 400

    with tempfile.TemporaryDirectory(prefix="kb_upload_") as tmp:
        save_path = Path(tmp) / f.filename
        f.save(str(save_path))

        svc = KnowledgeBaseService()
        res = svc.add_file(saved_file_path=str(save_path))
        logger.info("Knowledge: upload success file=%s chunks=%s", f.filename, res.added_chunks)
        return jsonify({"ok": True, "added_chunks": res.added_chunks, "index_dir": res.index_dir})

