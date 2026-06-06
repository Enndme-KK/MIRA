from __future__ import annotations

import json
import os
import re
import sys
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from dotenv import load_dotenv

# Allow running as a script from backend/
BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))
load_dotenv(dotenv_path=BACKEND_DIR / ".env", override=True)

from app import create_app  # noqa: E402
from app.db.models import PracticeBankQuestion  # noqa: E402
from app.db.session import create_script_session  # noqa: E402


TRAINING_DIR_DEFAULT = BACKEND_DIR / "专项训练"


@dataclass(frozen=True)
class ParsedMCQ:
    no: int
    stem: str
    options: list[str]
    answer: str
    explanation: str


_RE_Q_HEADER = re.compile(r"^\s*##\s*第\s*(\d+)\s*题\s*$", re.M)
_RE_OPT = re.compile(r"^\s*([ABCDE])\s*[\.、]\s*(.+?)\s*$")
_RE_ANSWER = re.compile(r"\*\*答案[:：]\s*([ABCDE])\s*\*\*", re.I)
_RE_EXPLAIN = re.compile(r"\*\*解析\*\*[:：]\s*(.+)\s*$")


def _read_text(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="ignore")


def _category_from_filename(name: str) -> str:
    base = name.replace(".md", "").strip()
    base = re.sub(r"\s*专项训练\s*$", "", base).strip()
    # keep consistent with frontend labels / backend filters
    aliases = {
        "Spring Boot": "Spring Boot",
        "计算机网络": "计算机网络",
        "系统设计": "系统设计",
        "操作系统": "操作系统",
        "算法": "算法",
        "Redis": "Redis",
        "MySQL": "MySQL",
        "Java": "Java",
        "Go": "Go",
        "Python": "Python",
    }
    for k, v in aliases.items():
        if k.lower() == base.lower():
            return v
    return base


def _parse_one_block(block: str, *, no: int) -> ParsedMCQ | None:
    lines = [ln.rstrip() for ln in (block or "").splitlines()]

    stem_lines: list[str] = []
    options_map: dict[str, str] = {}
    answer = ""
    explanation = ""

    i = 0
    while i < len(lines):
        ln = lines[i].strip()
        i += 1
        if not ln:
            continue

        m_ans = _RE_ANSWER.search(ln)
        if m_ans:
            answer = (m_ans.group(1) or "").strip().upper()[:1]
            continue

        m_exp = _RE_EXPLAIN.search(ln)
        if m_exp:
            explanation = (m_exp.group(1) or "").strip()
            # 支持解析跨多行（直到空行/分隔线/下一题）
            j = i
            extra: list[str] = []
            while j < len(lines):
                t = lines[j].strip()
                if not t:
                    break
                if t.startswith("---") or t.startswith("## "):
                    break
                if _RE_ANSWER.search(t) or _RE_EXPLAIN.search(t):
                    break
                extra.append(t)
                j += 1
            if extra:
                explanation = (explanation + "\n" + "\n".join(extra)).strip()
            continue

        m_opt = _RE_OPT.match(ln)
        if m_opt:
            letter = (m_opt.group(1) or "").strip().upper()[:1]
            text = (m_opt.group(2) or "").strip()
            if letter and text:
                options_map[letter] = text
            continue

        # ignore separators
        if ln.startswith("---"):
            continue

        # everything else before options/answer is part of stem
        stem_lines.append(ln)

    stem = "\n".join([s for s in stem_lines if s]).strip()
    # UI 目前固定 A-D 四选项；出现 E 选项/答案时直接跳过该题，避免前端渲染错位
    options = [options_map.get(x, "") for x in ("A", "B", "C", "D")]
    options = [o.strip() for o in options if o.strip()]
    if len(options) != 4:
        return None
    if answer not in ("A", "B", "C", "D"):
        return None
    if not stem:
        return None
    if not explanation:
        explanation = "（暂无解析）"

    return ParsedMCQ(no=no, stem=stem, options=options, answer=answer, explanation=explanation)


def parse_training_md(p: Path) -> tuple[str, list[ParsedMCQ], int]:
    md = _read_text(p).strip()
    if not md:
        return _category_from_filename(p.name), [], 0

    matches = list(_RE_Q_HEADER.finditer(md))
    if not matches:
        return _category_from_filename(p.name), [], 0

    blocks: list[ParsedMCQ] = []
    skipped = 0
    for idx, m in enumerate(matches):
        no = int(m.group(1))
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(md)
        block = md[start:end]
        q = _parse_one_block(block, no=no)
        if q is not None:
            blocks.append(q)
        else:
            skipped += 1

    return _category_from_filename(p.name), blocks, skipped


def _upsert_one(
    db,
    *,
    category: str,
    file_rel: str,
    q: ParsedMCQ,
    dry_run: bool,
) -> str:
    # Unique per question (table has unique constraint on source_path only)
    source_path = f"专项训练/{file_rel}::第{q.no}题"
    row = db.query(PracticeBankQuestion).filter(PracticeBankQuestion.source_path == source_path).one_or_none()
    now = datetime.now(UTC).replace(tzinfo=None)

    payload = {
        "title": f"{category} 第{q.no}题",
        "source_name": "专项训练",
        "source_url": "",
        "source_path": source_path,
        "stem_md": q.stem,
        "solution_md": q.explanation,
        "options_json": json.dumps(q.options, ensure_ascii=False),
        "correct_answer": q.answer,
        "explanation": q.explanation,
        "category": category,
        "difficulty": 2,
        "tags": "",
        "generation_status": "ready",
        "generation_error": "",
    }

    if row is None:
        row = PracticeBankQuestion(**payload)
        row.created_at = now
        row.updated_at = now
        if not dry_run:
            db.add(row)
        return "imported"

    for k, v in payload.items():
        setattr(row, k, v)
    row.updated_at = now
    return "updated"


def main() -> None:
    training_dir = Path(os.getenv("PRACTICE_TRAINING_DIR") or str(TRAINING_DIR_DEFAULT)).resolve()
    limit_files = int(os.getenv("PRACTICE_TRAINING_LIMIT_FILES") or "2000")
    dry_run = (os.getenv("PRACTICE_TRAINING_DRY_RUN") or "0") == "1"
    full_sync = (os.getenv("PRACTICE_TRAINING_FULL_SYNC") or "0") == "1"

    app = create_app(run_warmup=False)

    imported = 0
    updated = 0
    skipped_files = 0
    skipped_questions = 0
    errors = 0
    file_rows: dict[str, set[str]] = {}

    with app.app_context():
        db = create_script_session()

        files = sorted(training_dir.glob("*.md"))[:limit_files]
        for p in files:
            rel = p.name
            try:
                category, qs, skipped = parse_training_md(p)
                skipped_questions += int(skipped or 0)
                if not qs:
                    skipped_files += 1
                    continue
                file_rows[rel] = set()
                for q in qs:
                    status = _upsert_one(db, category=category, file_rel=rel, q=q, dry_run=dry_run)
                    file_rows[rel].add(f"专项训练/{rel}::第{q.no}题")
                    if status == "imported":
                        imported += 1
                    else:
                        updated += 1
            except Exception as e:
                errors += 1
                print(f"[error] {rel}: {e}", flush=True)
                continue

        # Optional full sync: delete rows not present in current md set (only for source_name=专项训练)
        deleted = 0
        if full_sync and file_rows:
            want = set().union(*file_rows.values())
            q = db.query(PracticeBankQuestion).filter(PracticeBankQuestion.source_name == "专项训练")
            for row in q.all():
                if str(row.source_path or "") not in want:
                    deleted += 1
                    if not dry_run:
                        db.delete(row)

        if not dry_run:
            db.commit()
        db.close()

    print(
        json.dumps(
            {
                "training_dir": str(training_dir),
                "dry_run": dry_run,
                "full_sync": full_sync,
                "imported": imported,
                "updated": updated,
                "deleted": deleted,
                "skipped_files": skipped_files,
                "skipped_questions": skipped_questions,
                "errors": errors,
            },
            ensure_ascii=False,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()

