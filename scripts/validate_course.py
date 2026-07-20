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
        "SLI": "Service Level Indicator",
        "LLMOps": "Large Language Model Operations",
        "DPIA": "Data Protection Impact Assessment",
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
        "NFR": "Non-functional Requirements",
        "UAT": "User Acceptance Testing",
        "Multimodal": "多模态",
        "Model Routing": "模型路由",
        "Statistical Power": "统计功效",
        "MDE": "Minimum Detectable Effect",
        "Blameless Postmortem": "无责复盘",
        "GMV": "Gross Merchandise Value",
        "CAPA": "Corrective and Preventive Action",
        "SemVer": "Semantic Versioning",
        "SBOM": "Software Bill of Materials",
        "RFC": "Request for Comments",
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


def check_four_full_type_cases() -> list[str]:
    """Protect the four product-type cases as full, auditable lifecycles."""
    errors: list[str] = []
    required = {
        "hardware-smart-inspection-device.md": (
            "这个案例要证明什么",
            "三年经济性",
            "决策权不是都在产品经理手里",
            "制造与召回门禁",
            "案例通过标准",
        ),
        "two-sided-campus-marketplace.md": (
            "这个案例要证明什么",
            "流动性与密度门槛",
            "多方决策权",
            "平台单位经济",
            "案例通过标准",
        ),
        "regulated-medical-triage.md": (
            "这个案例要证明什么",
            "数字化安全评测示范",
            "需求追溯矩阵",
            "纠正与预防措施",
            "案例通过标准",
        ),
        "open-source-ai-eval-platform.md": (
            "这个案例要证明什么",
            "治理与决策权",
            "一次供应链事件怎样闭环",
            "可持续经济模型与维护者容量",
            "案例通过标准",
        ),
    }
    for name, markers in required.items():
        text = (ROOT / "case-library" / name).read_text(encoding="utf-8")
        for marker in markers:
            if marker not in text:
                errors.append(f"full type case {name} missing audit marker: {marker}")

    index = (ROOT / "case-library/README.md").read_text(encoding="utf-8")
    if "四类专项交叉审计矩阵" not in index:
        errors.append("case library missing four-case cross-audit matrix")

    answers = (ROOT / "exercises/answers/type-case-projects.md").read_text(encoding="utf-8")
    for marker in ("智能门锁示例", "三侧结果表", "参考迁移矩阵", "数据库迁移重点"):
        if marker not in answers:
            errors.append(f"four-case worked answers missing: {marker}")
    return errors


def check_final_edition_assets() -> list[str]:
    """Check the files that turn a reading list into a complete course."""
    errors: list[str] = []
    core_docs = sorted((ROOT / "docs").glob("[0-1][0-9]-*.md"))
    if len(core_docs) != 20:
        errors.append(f"expected 20 core learning units, found {len(core_docs)}")
    for path in core_docs:
        text = path.read_text(encoding="utf-8")
        if not any(marker in text for marker in ("项目任务", "项目练习", "本章项目交付", "换场景迁移", "本章验收", "最终自检", "面试前自检", "## 🛠️")):
            errors.append(f"core unit missing exercise/project/acceptance element: {path.relative_to(ROOT)}")
        if "课程首页" not in text:
            errors.append(f"core unit missing course-home navigation: {path.relative_to(ROOT)}")

    full_cases = (
        "hardware-smart-inspection-device.md",
        "two-sided-campus-marketplace.md",
        "regulated-medical-triage.md",
        "open-source-ai-eval-platform.md",
    )
    for name in full_cases:
        path = ROOT / "case-library" / name
        if not path.exists():
            errors.append(f"missing full product-type case: {name}")
            continue
        text = path.read_text(encoding="utf-8")
        lifecycle_groups = (("MVP",), ("退场", "废弃"), ("风险", "安全"), ("运营", "维护", "上市后监测"))
        for alternatives in lifecycle_groups:
            if not any(concept in text for concept in alternatives):
                errors.append(f"full case {name} missing lifecycle concept group: {'/'.join(alternatives)}")

    required_answers = (
        ROOT / "exercises/answers/12-19-projects.md",
        ROOT / "exercises/answers/type-case-projects.md",
    )
    for path in required_answers:
        if not path.exists():
            errors.append(f"missing worked answer set: {path.relative_to(ROOT)}")

    artifacts = ROOT / "projects/customer-support-assistant/artifacts"
    required_artifacts = (
        "product-foundation.md",
        "business-and-stakeholders.md",
        "market-strategy-and-economics.md",
        "service-blueprint-and-state-machine.md",
        "ai-prd-example.md",
        "evaluation-report-example.md",
        "analytics-and-experiment-plan.md",
        "risk-register-example.md",
        "gtm-and-customer-success.md",
        "operations-and-incident-runbook.md",
        "retirement-and-portfolio-review.md",
    )
    for name in required_artifacts:
        if not (artifacts / name).exists():
            errors.append(f"missing lifecycle project artifact: {name}")

    labs = (ROOT / "labs/open-source-labs.md").read_text(encoding="utf-8")
    for lab in ("传统机器学习", "SQL 与产品分析", "开源实验平台", "平台与开源生态"):
        if lab not in labs:
            errors.append(f"open-source labs missing non-GenAI practice: {lab}")
    return errors


def check_known_correctness_regressions() -> list[str]:
    errors: list[str] = []
    for path in markdown_files():
        if "LMMOps" in path.read_text(encoding="utf-8"):
            errors.append(f"terminology typo in {path.relative_to(ROOT)}: LMMOps should be LLMOps")
    analytics = (ROOT / "docs/15-product-analytics-and-experimentation.md").read_text(encoding="utf-8")
    if "w.value_week = DATE_TRUNC('week', f.first_value_at) + INTERVAL '1 week'" not in analytics:
        errors.append("retention SQL no longer verifies activity in the next natural week")
    if "7 天转化" not in analytics or "不是留存" not in analytics:
        errors.append("analytics unit does not distinguish 7-day conversion from retention")
    return errors


def check_batch2_foundations() -> list[str]:
    """Protect the zero-to-solution depth added to learning units 00-04."""
    errors: list[str] = []
    required_sections = {
        "00-role-and-roadmap.md": (
            "PM 每天到底在做什么",
            "PM、项目经理和专业角色怎样分工",
            "完整决策例",
            "职责边界表",
        ),
        "01-product-fundamentals.md": (
            "研究方法不是只有访谈",
            "招募、样本和研究伦理",
            "待办任务（Jobs to Be Done，JTBD）",
            "总潜在市场（Total Addressable Market，TAM）",
        ),
        "02-ai-ml-llm-foundations.md": (
            "训练与推理",
            "先看任务输入输出",
            "可复核的选型例",
            "Prompt、RAG、微调的生命周期",
        ),
        "03-opportunity-discovery.md": (
            "治理可行性",
            "自建、购买还是合作",
            "完整机会判断",
            "本章验收",
        ),
        "04-solution-design.md": (
            "端到端架构",
            "工具权限卡示例",
            "失败优先设计",
            "本章验收",
        ),
    }
    for name, markers in required_sections.items():
        text = (ROOT / "docs" / name).read_text(encoding="utf-8")
        for marker in markers:
            if marker not in text:
                errors.append(f"batch 2 unit {name} missing required depth marker: {marker}")

    answers = (ROOT / "exercises/answers/chapter-projects.md").read_text(encoding="utf-8")
    for marker in ("职责边界示范", "阶段决定", "可测试验收示例", "明确不做"):
        if marker not in answers:
            errors.append(f"batch 2 worked answers missing: {marker}")
    return errors


def check_batch3_five_to_nine() -> list[str]:
    """Protect the executable depth added to learning units 05-09."""
    errors: list[str] = []
    required_sections = {
        "05-data-and-evaluation.md": (
            "先区分六个容易混淆的概念",
            "混淆矩阵",
            "完整评测决策示例",
            "本章验收",
        ),
        "06-ai-ux.md": (
            "一条完整 AI 体验有五个状态",
            "人工接管卡必须写六项",
            "记忆、个性化与隐私控制",
            "本章验收",
        ),
        "07-delivery-and-llmops.md": (
            "先理解：LLMOps 管什么",
            "上线门禁",
            "数字算例",
            "事故响应",
            "章节验收标准",
        ),
        "08-safety-governance.md": (
            "先分清：风险和已经发生的问题",
            "分层防御",
            "完整风险案例",
            "风险接受",
            "章节验收标准",
        ),
        "09-metrics-and-business.md": (
            "贯穿案例的指标树",
            "指标字典",
            "相关不等于因果",
            "单位经济",
            "章节验收标准",
        ),
    }
    for name, markers in required_sections.items():
        text = (ROOT / "docs" / name).read_text(encoding="utf-8")
        for marker in markers:
            if marker not in text:
                errors.append(f"batch 3 unit {name} missing required depth marker: {marker}")

    eval_answer = (ROOT / "exercises/answers/05-evaluation.md").read_text(encoding="utf-8")
    for marker in ("十二条样本的完整预期", "人工校准", "完整评测决策示范", "作业自检"):
        if marker not in eval_answer:
            errors.append(f"batch 3 evaluation answer missing: {marker}")

    project_answers = (ROOT / "exercises/answers/chapter-projects.md").read_text(encoding="utf-8")
    for marker in ("完整状态示范", "版本与发布示范", "完整风险登记示范", "单位经济示范"):
        if marker not in project_answers:
            errors.append(f"batch 3 worked answers missing: {marker}")
    return errors


def check_batch4_ten_to_fourteen() -> list[str]:
    """Protect the decision, evidence and delivery depth added to units 10-14."""
    errors: list[str] = []
    required_sections = {
        "10-advanced-systems.md": (
            "一张复杂性决策单",
            "完整 RAG 诊断例",
            "一张工具权限卡",
            "什么时候值得平台化",
            "章节验收标准",
        ),
        "11-portfolio-and-interview.md": (
            "先建立证据等级",
            "结论—证据—产物",
            "三种表达长度",
            "STAR-A",
            "章节验收标准",
        ),
        "12-business-context-and-stakeholders.md": (
            "明确决策权与升级路径",
            "把判断写成数字",
            "冲突处理示范",
            "换场景迁移",
            "章节验收标准",
        ),
        "13-market-strategy-and-business-model.md": (
            "先选细分市场",
            "完整竞品拆解",
            "一页战略选择示例",
            "不同产品类型怎样迁移",
            "章节验收标准",
        ),
        "14-product-design-and-delivery.md": (
            "需求最小模板",
            "非功能需求",
            "三种测试不要混淆",
            "发布就绪与回滚",
            "章节验收标准",
        ),
    }
    for name, markers in required_sections.items():
        text = (ROOT / "docs" / name).read_text(encoding="utf-8")
        for marker in markers:
            if marker not in text:
                errors.append(f"batch 4 unit {name} missing required depth marker: {marker}")

    project_answers = (ROOT / "exercises/answers/chapter-projects.md").read_text(encoding="utf-8")
    for marker in (
        "复杂性决策表",
        "完整 RAG 诊断示范",
        "证据等级标注",
        "结论—证据—产物示范",
    ):
        if marker not in project_answers:
            errors.append(f"batch 4 worked answers missing: {marker}")

    advanced_answers = (ROOT / "exercises/answers/12-19-projects.md").read_text(encoding="utf-8")
    for marker in (
        "数字化业务结果链",
        "利益相关方决策表",
        "细分与滩头市场",
        "市场与三档经济模型",
        "最小完整需求",
        "验收组合",
    ):
        if marker not in advanced_answers:
            errors.append(f"batch 4 advanced answer missing: {marker}")
    return errors


def check_batch5_fifteen_to_nineteen() -> list[str]:
    """Protect the analytics, growth, decision-product and leadership capstone depth."""
    errors: list[str] = []
    required_sections = {
        "15-product-analytics-and-experimentation.md": (
            "一条指标必须配一张",
            "不能做 A/B 测试时怎么办",
            "完整实验例",
            "换场景迁移",
            "章节验收标准",
        ),
        "16-gtm-growth-and-customer-success.md": (
            "完整个人产品案例",
            "一张可执行的 GTM 作战卡",
            "单位经济与简化损益例",
            "不同产品类型的增长约束",
            "章节验收标准",
        ),
        "17-traditional-ai-and-decision-products.md": (
            "用 1000 笔订单手算混淆矩阵",
            "完整排序案例",
            "用成本选择阈值",
            "换场景迁移：智能巡检硬件",
            "章节验收标准",
        ),
        "18-platform-portfolio-and-leadership.md": (
            "平台采用漏斗",
            "三年总拥有成本",
            "一次完整组合评审",
            "换场景迁移：开源 AI 评测平台",
            "章节验收标准",
        ),
        "19-senior-capstone.md": (
            "12 项不是 12 份孤立文档",
            "建议完成节奏与阶段门",
            "证据等级与真实性声明",
            "最终答辩结构",
            "最终通过门槛",
        ),
    }
    for name, markers in required_sections.items():
        text = (ROOT / "docs" / name).read_text(encoding="utf-8")
        for marker in markers:
            if marker not in text:
                errors.append(f"batch 5 unit {name} missing required depth marker: {marker}")

    answers = (ROOT / "exercises/answers/12-19-projects.md").read_text(encoding="utf-8")
    for marker in (
        "指标身份证示范",
        "不能随机时",
        "面向个人的 AI 面试教练",
        "混淆矩阵与阈值",
        "平台策略与采用",
        "真实性声明示范",
        "六周完成门",
    ):
        if marker not in answers:
            errors.append(f"batch 5 advanced answer missing: {marker}")

    questions = (ROOT / "exercises/question-bank.md").read_text(encoding="utf-8")
    for marker in (
        "不能随机实验时怎样降低误判",
        "个人产品的注册为什么不等于激活",
        "怎样从混淆矩阵选择阈值",
        "为什么强制迁移率不是平台成功",
        "怎样证明 12 项产出属于同一条证据链",
    ):
        if marker not in questions:
            errors.append(f"batch 5 question coverage missing: {marker}")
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
        check_four_full_type_cases,
        check_final_edition_assets,
        check_known_correctness_regressions,
        check_batch2_foundations,
        check_batch3_five_to_nine,
        check_batch4_ten_to_fourteen,
        check_batch5_fifteen_to_nineteen,
        check_eval_csv,
    )
    errors = [error for check in checks for error in check()]
    if errors:
        print("Course validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Course validation passed: links, anchors, navigation, terminology, exercises, lifecycle branches, final-edition assets, batch depth checks, correctness regressions and eval data are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
