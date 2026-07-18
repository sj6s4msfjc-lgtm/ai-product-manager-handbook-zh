"""Validate local course links and teaching data without third-party packages."""

from __future__ import annotations

import csv
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_LINK = re.compile(r"\[[^]]+\]\(([^)]+)\)")


def check_markdown_links() -> list[str]:
    errors: list[str] = []
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        for target in MARKDOWN_LINK.findall(path.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            clean_target = target.split("#", 1)[0]
            resolved = (path.parent / clean_target).resolve()
            if not resolved.exists():
                errors.append(f"broken link: {path.relative_to(ROOT)} -> {target}")
    return errors


def check_eval_csv() -> list[str]:
    path = ROOT / "projects/customer-support-assistant/data/eval.csv"
    required = {"id", "segment", "question", "expected_source", "expected_behavior", "risk"}
    errors: list[str] = []
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        errors.append("eval.csv has no rows")
        return errors
    missing = required - set(rows[0])
    if missing:
        errors.append(f"eval.csv missing columns: {sorted(missing)}")
    ids = [row["id"] for row in rows]
    if len(ids) != len(set(ids)):
        errors.append("eval.csv contains duplicate ids")
    knowledge_dir = path.parent / "knowledge-base"
    allowed_risks = {"low", "medium", "high"}
    for row in rows:
        source = row.get("expected_source", "").strip()
        if source and not (knowledge_dir / source).exists():
            errors.append(f"eval.csv {row['id']} references missing source: {source}")
        if row.get("risk") not in allowed_risks:
            errors.append(f"eval.csv {row['id']} has invalid risk: {row.get('risk')}")
    return errors


def main() -> int:
    errors = check_markdown_links() + check_eval_csv()
    if errors:
        print("Course validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Course validation passed: local links and eval data are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
