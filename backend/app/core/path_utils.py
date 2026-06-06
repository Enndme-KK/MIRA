from __future__ import annotations

import os
import tempfile
from pathlib import Path


def windows_short_path(path: str | Path) -> str:
    """
    FAISS (C++ fopen) on Windows may fail with non-ASCII paths.
    Convert to 8.3 short path when possible.
    """
    p = str(path)
    if os.name != "nt":
        return p

    try:
        import ctypes

        GetShortPathNameW = ctypes.windll.kernel32.GetShortPathNameW
        GetShortPathNameW.argtypes = [ctypes.c_wchar_p, ctypes.c_wchar_p, ctypes.c_uint]
        GetShortPathNameW.restype = ctypes.c_uint

        buf = ctypes.create_unicode_buffer(4096)
        r = GetShortPathNameW(p, buf, 4096)
        if r == 0:
            return p
        return buf.value
    except Exception:
        return p


def _has_non_ascii(s: str) -> bool:
    try:
        s.encode("ascii")
        return False
    except Exception:
        return True


def windows_ascii_dir_alias(target_dir: str | Path, *, alias_name: str = "rag_index_ascii") -> str:
    """
    Create a directory junction with ASCII-only path pointing to target_dir.
    This avoids FAISS failing to open non-ASCII paths on Windows.

    Returns: path to alias dir (ASCII) if created, otherwise original dir.
    """
    p = Path(target_dir)
    if os.name != "nt":
        return str(p)

    if not _has_non_ascii(str(p)):
        return str(p)

    # Place alias under an ASCII-only root (avoid Chinese path).
    # You may override by setting env: RAG_ASCII_ALIAS_ROOT, e.g. C:\rag_cache
    root = os.getenv("RAG_ASCII_ALIAS_ROOT") or os.path.join(tempfile.gettempdir(), "rag_cache")
    cache_root = Path(root)
    cache_root.mkdir(parents=True, exist_ok=True)
    alias_dir = cache_root / alias_name

    # If already exists and points to a live target, reuse it.
    if alias_dir.exists():
        return str(alias_dir)
    # A stale junction/symlink may still "exist" lexically while its target no longer resolves.
    # Remove it so we can recreate a fresh ASCII-only alias.
    if os.path.lexists(alias_dir):
        try:
            os.rmdir(alias_dir)
        except Exception:
            try:
                os.unlink(alias_dir)
            except Exception:
                pass

    # Create junction: mklink /J alias target
    cmd = f'cmd /c mklink /J "{alias_dir}" "{p}"'
    rc = os.system(cmd)
    if rc == 0 and alias_dir.exists():
        return str(alias_dir)

    # Fallback to original if junction creation failed
    return str(p)

