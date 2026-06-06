from __future__ import annotations

import json
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

# Allow running as a script from backend/
BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))
load_dotenv(dotenv_path=BACKEND_DIR / ".env", override=True)

from app import create_app  # noqa: E402
from app.db.session import create_script_session  # noqa: E402
from app.db.models import PracticeBankQuestion  # noqa: E402
from app.providers.llm.siliconflow import SiliconFlowClient  # noqa: E402


NOTES_DIR_DEFAULT = Path(__file__).resolve().parents[2] / "interview_robot" / "notes"


@dataclass(frozen=True)
class ParsedNote:
    title: str
    source_url: str
    stem_md: str
    solution_md: str


def _read_text(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="ignore")


def _extract_title(md: str, fallback: str) -> str:
    m = re.search(r"^\s*#\s+(.+?)\s*$", md, re.M)
    if m:
        return m.group(1).strip()[:255]
    return fallback.strip()[:255]


def _extract_first_url(md: str) -> str:
    m = re.search(r"\((https?://[^)]+)\)", md)
    return (m.group(1).strip() if m else "")[:1024]


def _section(md: str, header: str) -> str:
    # very simple markdown section slicing by "## <header>"
    pattern = rf"^##\s+{re.escape(header)}\s*$"
    m = re.search(pattern, md, re.M)
    if not m:
        return ""
    start = m.end()
    # next section starts with ^##\s+
    m2 = re.search(r"^##\s+.+$", md[start:], re.M)
    end = start + (m2.start() if m2 else len(md[start:]))
    return md[start:end].strip()


def _strip_html(s: str) -> str:
    # quick-and-safe: remove tags, keep text
    t = re.sub(r"<[^>]+>", " ", s or "")
    t = re.sub(r"\s+", " ", t).strip()
    return t


def parse_note_file(p: Path) -> ParsedNote | None:
    md = _read_text(p).strip()
    if not md:
        return None
    title = _extract_title(md, fallback=p.stem)
    source_url = _extract_first_url(md)
    stem = _section(md, "题目描述") or ""
    sol = _section(md, "解题思路") or ""
    # Only import "single problem solution" style notes:
    if not stem and not sol:
        return None
    # 过滤：题目描述如果几乎只有图片/HTML，前端展示会很怪，先跳过
    stem_text = _strip_html(stem)
    if stem and len(stem_text) < 15 and ("<img" in stem or "http" in stem):
        return None
    return ParsedNote(title=title, source_url=source_url, stem_md=stem, solution_md=sol)


def build_mcq_by_llm(llm: SiliconFlowClient, note: ParsedNote) -> dict:
    """
    Convert an open question to a single-choice question.
    Must output strict JSON with:
      options: ["A....", "B....", "C....", "D...."]
      answer: "A|B|C|D"
      explanation: "..."
      difficulty: 1-5
      tags: ["..."]
    """
    system = (
        "你是面试刷题题库的出题官。"
        "请把给定题目转成单选题（4个选项），要求只有1个正确选项，"
        "其余3个是高质量干扰项（贴近但错误）。"
        "必须严格输出 JSON，禁止输出任何多余文字。"
    )
    user = (
        "请基于【题目描述】与【参考解题思路】生成单选题。\n\n"
        f"【题目标题】{note.title}\n"
        f"【题目描述】\n{note.stem_md}\n\n"
        f"【参考解题思路】\n{note.solution_md}\n\n"
        "输出 JSON schema：\n"
        '{\n'
        '  "options": ["A. ...", "B. ...", "C. ...", "D. ..."],\n'
        '  "answer": "A",\n'
        '  "explanation": "用2-5句话解释为什么正确选项正确，以及常见误区",\n'
        '  "difficulty": 1,\n'
        '  "tags": ["二叉树","递归"]\n'
        "}\n"
    )
    reply = llm.chat(
        messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
        temperature=0.15,
        model="deepseek-ai/DeepSeek-R1",
    )
    raw = (reply.content or "").strip()
    data = json.loads(raw)
    return data


def _normalize_options(options: list[str]) -> list[str]:
    out: list[str] = []
    for x in options or []:
        t = str(x or "").strip()
        if not t:
            continue
        out.append(t)
    return out


def _is_bad_mcq(options: list[str], answer: str, explanation: str) -> bool:
    if len(options) != 4:
        return True
    if answer not in ("A", "B", "C", "D"):
        return True
    if not explanation or len(explanation) < 8:
        return True
    # basic format check: options should start with "A." etc
    letters = ["A.", "B.", "C.", "D."]
    for i, prefix in enumerate(letters):
        if not str(options[i]).lstrip().startswith(prefix):
            return True
    # content de-dup (avoid template identical choices)
    bodies = [re.sub(r"^\s*[ABCD]\.\s*", "", o).strip() for o in options]
    if len(set(bodies)) < 4:
        return True
    # too short / too similar
    if any(len(b) < 6 for b in bodies):
        return True
    return False


def build_mcq_by_llm_with_retry(llm: SiliconFlowClient, note: ParsedNote, *, max_try: int = 2) -> dict:
    last_exc: Exception | None = None
    for i in range(max_try + 1):
        try:
            mcq = build_mcq_by_llm(llm, note)
            options = _normalize_options(mcq.get("options") or [])
            answer = str(mcq.get("answer") or "").strip().upper()[:1]
            explanation = str(mcq.get("explanation") or "").strip()
            if _is_bad_mcq(options, answer, explanation):
                raise ValueError("bad mcq quality")
            mcq["options"] = options
            mcq["answer"] = answer
            mcq["explanation"] = explanation
            return mcq
        except Exception as e:
            last_exc = e
            # slight prompt nudge by appending constraint into note title for next try
            note = ParsedNote(
                title=f"{note.title}（注意：选项必须不同且结合题干，禁止通用模板）",
                source_url=note.source_url,
                stem_md=note.stem_md,
                solution_md=note.solution_md,
            )
            continue
    raise last_exc or RuntimeError("failed to build mcq")


def main():
    notes_dir = Path(os.getenv("PRACTICE_NOTES_DIR") or str(NOTES_DIR_DEFAULT)).resolve()
    limit = int(os.getenv("PRACTICE_IMPORT_LIMIT") or "200")
    dry_run = (os.getenv("PRACTICE_IMPORT_DRY_RUN") or "0") == "1"
    use_llm = (os.getenv("PRACTICE_IMPORT_USE_LLM") or "1") == "1"

    app = create_app(run_warmup=False)
    llm = SiliconFlowClient() if use_llm else None

    imported = 0
    skipped = 0
    updated = 0

    with app.app_context():
        db = create_script_session()
        # heuristic: import files like "27. xxx.md" first (algorithm practice set)
        files = sorted(notes_dir.glob("*.md"))
        files = [p for p in files if re.match(r"^\d+(\.\d+)?\.\s+.+\.md$", p.name)]
        for p in files[:limit]:
            print(f"[import] {p.name}", flush=True)
            note = parse_note_file(p)
            if note is None:
                skipped += 1
                continue

            source_path = str(p.relative_to(notes_dir))
            row = (
                db.query(PracticeBankQuestion)
                .filter(PracticeBankQuestion.source_path == source_path)
                .one_or_none()
            )

            options: list[str] = []
            answer = ""
            explanation = ""
            difficulty = 2
            tags: list[str] = []
            if llm is not None:
                mcq = build_mcq_by_llm_with_retry(llm, note, max_try=2)
                options = mcq.get("options") or []
                answer = str(mcq.get("answer") or "").strip().upper()[:1]
                explanation = str(mcq.get("explanation") or "").strip()
                difficulty = int(mcq.get("difficulty") or 2)
                tags = mcq.get("tags") or []
            else:
                # Minimal fallback: store raw stem/solution first; MCQ fields can be generated later.
                explanation = "（待生成单选题解析）"

            if row is None:
                row = PracticeBankQuestion(
                    title=note.title,
                    source_name="notes",
                    source_url=note.source_url,
                    source_path=source_path,
                    stem_md=note.stem_md,
                    solution_md=note.solution_md,
                    options_json=json.dumps(options, ensure_ascii=False),
                    correct_answer=answer,
                    explanation=explanation,
                    category="算法",
                    difficulty=max(1, min(difficulty, 5)),
                    tags=",".join([str(t).strip() for t in tags if str(t).strip()])[:255],
                )
                if not dry_run:
                    db.add(row)
                    db.commit()
                imported += 1
            else:
                row.title = note.title
                row.source_url = note.source_url
                row.stem_md = note.stem_md
                row.solution_md = note.solution_md
                # 若本次没启用 LLM（options 为空），不要覆盖已存在的四选项/答案
                if options:
                    row.options_json = json.dumps(options, ensure_ascii=False)
                    row.correct_answer = answer
                    row.explanation = explanation
                row.difficulty = max(1, min(difficulty, 5))
                row.tags = ",".join([str(t).strip() for t in tags if str(t).strip()])[:255]
                if not dry_run:
                    db.commit()
                updated += 1
        db.close()

        print(
            json.dumps(
                {"notes_dir": str(notes_dir), "imported": imported, "updated": updated, "skipped": skipped, "dry_run": dry_run},
                ensure_ascii=False,
            )
        )


if __name__ == "__main__":
    main()

