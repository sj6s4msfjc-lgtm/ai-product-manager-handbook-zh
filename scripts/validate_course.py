"""Validate course links, navigation, terminology, answers and teaching data."""

from __future__ import annotations

import csv
import re
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_LINK = re.compile(r"\[[^]]+\]\(([^)]+)\)")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.MULTILINE)


def markdown_files() -> list[Path]:
    return [path for path in ROOT.rglob("*.md") if ".git" not in path.parts]


def github_slug(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text).strip().lower()
    text = re.sub(r"[`*_~]", "", text)
    text = re.sub(r"[^\w\-\u4e00-\u9fff ]", "", text)
    return re.sub(r"\s+", "-", text)


def anchors_for(path: Path) -> set[str]:
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    for heading in HEADING.findall(path.read_text(encoding="utf-8")):
        base = github_slug(heading)
        count = counts.get(base, 0)
        anchors.add(base if count == 0 else f"{base}-{count}")
        counts[base] = count + 1
    return anchors


def check_markdown_links() -> list[str]:
    errors: list[str] = []
    for path in markdown_files():
        for target in MARKDOWN_LINK.findall(path.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            file_target, _, anchor = target.partition("#")
            resolved = path if not file_target else (path.parent / unquote(file_target)).resolve()
            if not resolved.exists():
                errors.append(f"broken link: {path.relative_to(ROOT)} -> {target}")
                continue
            if anchor and resolved.suffix == ".md" and unquote(anchor) not in anchors_for(resolved):
                errors.append(f"broken anchor: {path.relative_to(ROOT)} -> {target}")
    return errors


def check_navigation() -> list[str]:
    errors: list[str] = []
    required = list((ROOT / "docs").glob("*.md")) + [
        ROOT / "start-here/product-lifecycle.md",
        ROOT / "start-here/product-type-branches.md",
    ]
    for path in required:
        text = path.read_text(encoding="utf-8")
        if "🧭" not in text:
            errors.append(f"missing breadcrumb: {path.relative_to(ROOT)}")
        if "课程首页" not in text[-600:]:
            errors.append(f"missing footer navigation: {path.relative_to(ROOT)}")
    return errors


def check_terminology() -> list[str]:
    errors: list[str] = []
    glossary = (ROOT / "start-here/glossary.md").read_text(encoding="utf-8")
    required_terms = {
        "JTBD": "Jobs to Be Done",
        "TAM": "Total Addressable Market",
        "SAM": "Serviceable Available Market",
        "SOM": "Serviceable Obtainable Market",
        "MVP": "Minimum Viable Product",
        "PRD": "Product Requirements Document",
        "GTM": "Go-to-Market",
        "CAC": "Customer Acquisition Cost",
        "LTV": "Lifetime Value",
        "LLM": "Large Language Model",
        "RAG": "Retrieval-Augmented Generation",
        "HITL": "Human-in-the-Loop",
        "API": "Application Programming Interface",
        "SDK": "Software Development Kit",
        "SLO": "Service Level Objective",
        "NLP": "Natural Language Processing",
        "CV": "Computer Vision",
        "UX": "User Experience",
        "Rubric": "评分量表",
        "Baseline": "基线",
        "Owner": "责任人",
        "Temperature": "采样温度",
        "OKR": "Objectives and Key Results",
        "IA": "Information Architecture",
        "NRR": "Net Revenue Retention",
        "DX": "Developer Experience",
        "RTO": "Recovery Time Objective",
        "RPO": "Recovery Point Objective",
        "Cohort Analysis": "队列分析",
        "Statistical Significance": "统计显著性",
        "Confidence Interval": "置信区间",
        "Multi-tenancy": "多租户",
    }
    for abbreviation, full_name in required_terms.items():
        if abbreviation not in glossary or full_name not in glossary:
            errors.append(f"glossary missing standardized term: {full_name} ({abbreviation})")
    banned = {"人在回路（People-in-the-Loop", "速查卡"}
    for path in markdown_files():
        text = path.read_text(encoding="utf-8")
        for phrase in banned:
            if phrase in text:
                errors.append(f"deprecated terminology/style in {path.relative_to(ROOT)}: {phrase}")
    return errors


def check_exercise_coverage() -> list[str]:
    errors: list[str] = []
    coverage = (ROOT / "exercises/coverage-matrix.md").read_text(encoding="utf-8")
    for chapter in range(20):
        label = f"{chapter:02d} "
        if label not in coverage:
            errors.append(f"exercise coverage missing chapter {chapter:02d}")
    self_checks = (ROOT / "exercises/self-checks.md").read_text(encoding="utf-8")
    if self_checks.count("<details>") != self_checks.count("</details>"):
        errors.append("self-check answer details tags are unbalanced")
    if self_checks.count("<details>") < 12:
        errors.append("self-checks do not provide answers for all chapters")
    question_bank = (ROOT / "exercises/question-bank.md").read_text(encoding="utf-8")
    if question_bank.count("<details>") != question_bank.count("</details>"):
        errors.append("question-bank answer details tags are unbalanced")
    for chapter in range(20):
        if f"## {chapter:02d} " not in question_bank:
            errors.append(f"question bank missing chapter {chapter:02d}")
    if question_bank.count("<details>") < 20:
        errors.append("question bank does not provide answers for all 20 learning units")
    return errors


def check_lifecycle_branches() -> list[str]:
    errors: list[str] = []
    lifecycle = (ROOT / "start-here/product-lifecycle.md").read_text(encoding="utf-8")
    for stage in ("问题发现", "市场与替代", "机会与策略", "方案与验证", "需求与计划", "开发到发布", "采用与商业", "运营与迭代", "转型或退场"):
        if stage not in lifecycle:
            errors.append(f"lifecycle missing stage: {stage}")
    branches = (ROOT / "start-here/product-type-branches.md").read_text(encoding="utf-8")
    for product_type in ("消费软件", "企业软件", "平台/API", "内部工具", "双边/多边市场", "硬件", "数据/算法", "强监管", "开源/生态"):
        if product_type not in branches:
            errors.append(f"product branch missing: {product_type}")
    return errors


def check_eval_csv() -> list[str]:
    path = ROOT / "projects/customer-support-assistant/data/eval.csv"
    required = {"id", "segment", "question", "expected_source", "expected_behavior", "risk"}
    errors: list[str] = []
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        return ["eval.csv has no rows"]
    missing = required - set(rows[0])
    if missing:
        errors.append(f"eval.csv missing columns: {sorted(missing)}")
    ids = [row["id"] for row in rows]
    if len(ids) != len(set(ids)):
        errors.append("eval.csv contains duplicate ids")
    knowledge_dir = path.parent / "knowledge-base"
    for row in rows:
        source = row.get("expected_source", "").strip()
        if source and not (knowledge_dir / source).exists():
            errors.append(f"eval.csv {row['id']} references missing source: {source}")
        if row.get("risk") not in {"low", "medium", "high"}:
            errors.append(f"eval.csv {row['id']} has invalid risk: {row.get('risk')}")
    return errors


def main() -> int:
    checks = (
        check_markdown_links,
        check_navigation,
        check_terminology,
        check_exercise_coverage,
        check_lifecycle_branches,
        check_eval_csv,
    )
    errors = [error for check in checks for error in check()]
    if errors:
        print("Course validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Course validation passed: links, anchors, navigation, terminology, exercises, lifecycle branches and eval data are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
