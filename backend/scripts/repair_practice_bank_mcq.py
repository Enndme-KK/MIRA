from __future__ import annotations

import json
import os
import re
import sys
import time
from pathlib import Path

from dotenv import load_dotenv

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))
load_dotenv(dotenv_path=BACKEND_DIR / ".env", override=True)

from app import create_app  # noqa: E402
from app.db.models import PracticeBankQuestion  # noqa: E402
from app.db.session import create_script_session  # noqa: E402
from app.providers.llm.siliconflow import SiliconFlowClient  # noqa: E402

from scripts.import_practice_bank_from_notes import (  # noqa: E402
    ParsedNote,
    build_mcq_by_llm_with_retry,
)


def _looks_like_template(options: list[str]) -> bool:
    bodies = [re.sub(r"^\s*[ABCD]\.\s*", "", str(o)).strip() for o in options]
    return len(set(bodies)) < 4


def main():
    limit = int(os.getenv("PRACTICE_REPAIR_LIMIT") or "50")
    dry_run = (os.getenv("PRACTICE_REPAIR_DRY_RUN") or "0") == "1"
    only_empty = (os.getenv("PRACTICE_REPAIR_ONLY_EMPTY") or "0") == "1"
    per_item_timeout = int(os.getenv("PRACTICE_REPAIR_ITEM_TIMEOUT_SEC") or "240")

    app = create_app(run_warmup=False)
    llm = SiliconFlowClient()

    repaired = 0
    scanned = 0

    with app.app_context():
        db = create_script_session()
        rows = (
            db.query(PracticeBankQuestion)
            .order_by(PracticeBankQuestion.id.asc())
            .all()
        )
        for row in rows:
            scanned += 1
            if repaired >= limit:
                break

            try:
                opts = json.loads(row.options_json or "[]")
            except Exception:
                opts = []

            bad = False
            if only_empty:
                bad = (not opts) or (not (row.correct_answer or "").strip())
            else:
                bad = (not opts) or _looks_like_template(opts)

            if not bad:
                continue

            t0 = time.time()
            note = ParsedNote(
                title=row.title,
                source_url=row.source_url or "",
                stem_md=row.stem_md or "",
                solution_md=row.solution_md or "",
            )
            try:
                # mark pending so practice won't pick it mid-repair
                row.generation_status = "pending"
                row.generation_error = ""
                row.generation_tries = int(getattr(row, "generation_tries", 0) or 0) + 1
                if not dry_run:
                    db.commit()

                mcq = build_mcq_by_llm_with_retry(llm, note, max_try=2)
                row.options_json = json.dumps(mcq.get("options") or [], ensure_ascii=False)
                row.correct_answer = str(mcq.get("answer") or "").strip().upper()[:1]
                row.explanation = str(mcq.get("explanation") or "").strip()
                row.difficulty = max(1, min(int(mcq.get("difficulty") or row.difficulty or 2), 5))
                tags = mcq.get("tags") or []
                row.tags = ",".join([str(t).strip() for t in tags if str(t).strip()])[:255]
                row.generation_status = "ready"
                row.generation_error = ""

                if not dry_run:
                    db.commit()
                repaired += 1
                cost = int((time.time() - t0) * 1000)
                if cost > per_item_timeout * 1000:
                    print(f"[warn] slow_item id={row.id} ms={cost}", flush=True)
                print(f"[repaired] id={row.id} title={row.title}", flush=True)
            except Exception as e:
                # 关键修复：遇到超时/网络抖动不要崩溃，跳过继续修下一题
                if not dry_run:
                    db.rollback()
                try:
                    row.generation_status = "failed"
                    row.generation_error = f"{type(e).__name__}: {str(e)[:200]}"
                    if not dry_run:
                        db.commit()
                except Exception:
                    if not dry_run:
                        db.rollback()
                print(f"[skip] id={row.id} title={row.title} err={type(e).__name__}", flush=True)
                time.sleep(0.5)
                continue

        db.close()

    print(json.dumps({"scanned": scanned, "repaired": repaired, "dry_run": dry_run}, ensure_ascii=False))


if __name__ == "__main__":
    main()

