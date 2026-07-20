# AI 产品经理全栈课程（中文）｜第三版·完整生命周期版

一套面向零基础、转岗者和初入职场者的开源课程。目标不是背术语或做一个能聊天的 Demo，而是独立走完一个产品从机会出现、立项、发现、设计、交付、发布、增长、运营到退出的完整生命周期，并知道 AI 在哪些环节增加了新的责任。

> [!IMPORTANT]
> **任何产品都能找到自己的主干，但不会被强行套进同一套细节。** 所有产品共享一条生命周期骨架；消费软件、企业软件、平台/API、内部工具、双边市场、硬件、数据/算法、强监管和开源生态产品，再按条件进入自己的分支。

## 先看懂整张地图

```mermaid
flowchart LR
    A[理解业务与环境] --> B[发现用户问题]
    B --> C[判断市场与机会]
    C --> D{是否值得立项?}
    D -- 否 --> B
    D -- 是 --> E[定义策略与成功标准]
    E --> F[设计方案与验证原型]
    F --> G{是否需要 AI?}
    G -- 否 --> H[规则/流程/普通软件方案]
    G -- 是 --> I[数据/模型/评测/人机协作方案]
    H --> J[PRD 路线图与交付]
    I --> J
    J --> K[测试 验收 发布]
    K --> L[采用 增长 商业化]
    L --> M[监控 运营 迭代]
    M --> N{继续/转型/退场?}
    N -- 继续 --> B
    N -- 转型 --> E
    N -- 退场 --> O[迁移用户 数据归档与复盘]
```

这不是单向瀑布流程。发现、验证、交付和运营会反复循环；产品经理的工作，是在每一轮用证据减少最大的不确定性。

- [产品完整生命周期：每一阶段做什么、产出什么](start-here/product-lifecycle.md)
- [九类产品的分支地图：哪些步骤相同、哪些必须增加](start-here/product-type-branches.md)
- [AI PM 角色、三类岗位与能力地图](docs/00-role-and-roadmap.md)

## 三层课程结构

### 主线：一个产品的一生

> [!TIP]
> **现在共有 20 个核心学习单元，不再拘泥于 12 章。** 编号用于稳定引用；真正的推荐顺序按产品生命周期排列。因此新补的 12—19 会插入原章节之间，11“作品集”最后阅读。

| 生命周期阶段 | 要回答的决策 | 按顺序学习 | 最低产出 |
|---|---|---|---|
| 0. 全景与起点 | PM 到底负责什么，我从哪里开始？ | [00 角色与地图](docs/00-role-and-roadmap.md) | 起点自评、生命周期图 |
| 1. 业务与组织 | 公司为何现在做，谁影响结果？ | [12 业务环境、价值链与利益相关方](docs/12-business-context-and-stakeholders.md) | 结果链、价值链、相关方地图 |
| 2. 用户、市场与战略 | 谁有何问题，市场是否值得，凭什么赢？ | [01 产品基本功](docs/01-product-fundamentals.md) → [13 市场、竞争与商业模式](docs/13-market-strategy-and-business-model.md) | 证据、JTBD、市场模型、产品战略 |
| 3. AI 与机会判断 | 是否需要 AI，最危险假设是什么？ | [02 AI 基础](docs/02-ai-ml-llm-foundations.md) → [03 机会发现](docs/03-opportunity-discovery.md) | 非 AI 基线、机会画布、Go/No-go |
| 4. 产品设计与需求 | 流程怎样工作，团队如何交付？ | [14 产品设计与交付](docs/14-product-design-and-delivery.md) → [04 AI 方案设计](docs/04-solution-design.md) | 服务蓝图、原型、PRD、验收标准 |
| 5. 数据、实验与 Eval | 怎样定义“足够好”，如何证明因果？ | [15 产品分析与实验](docs/15-product-analytics-and-experimentation.md) → [05 AI 数据与评测](docs/05-data-and-evaluation.md) | 指标树、埋点、实验、Eval |
| 6. 体验、安全与交付 | 如何让概率能力可理解、可靠、可控？ | [06 AI 体验](docs/06-ai-ux.md) → [08 安全治理](docs/08-safety-governance.md) → [07 交付与 LLMOps](docs/07-delivery-and-llmops.md) | 失败体验、HITL、风险登记、发布/回滚 |
| 7. GTM、增长与商业 | 用户为何采用、留下、付费和续费？ | [16 GTM、增长与客户成功](docs/16-gtm-growth-and-customer-success.md) → [09 指标与商业](docs/09-metrics-and-business.md) | GTM、定价、漏斗、单位经济 |
| 8. 类型分支与规模化 | 传统 AI、Agent、平台和组合怎样取舍？ | [17 传统 AI 与决策产品](docs/17-traditional-ai-and-decision-products.md) → [10 进阶系统](docs/10-advanced-systems.md) → [18 平台、组合与领导力](docs/18-platform-portfolio-and-leadership.md) | 阈值/干预、架构、平台策略、组合评审 |
| 9. 综合验证与证明 | 能否处理冲突、异常、退场并讲清证据？ | [19 高级结业项目](docs/19-senior-capstone.md) → [11 作品集与工作表达](docs/11-portfolio-and-interview.md) | 生命周期档案、答辩、作品集 |

### 支线：通用概念与岗位专项

- [概念解释中心](concepts/README.md)：内容治理、系统集成、JTBD 与用户画像、TAM/SAM/SOM 等需要展开的概念。
- [中英文术语与易混概念](start-here/glossary.md)：统一首次出现格式、缩写和深入学习链接。
- [三类 AI PM](docs/00-role-and-roadmap.md#三类-ai-pm哪些相同哪些不同)：AI 功能型、AI 原生应用型、AI 平台型。
- [进阶系统](docs/10-advanced-systems.md)：RAG、Agent、多模态、路由、平台与自建模型，只在岗位需要时深入。

### 实战：一条贯穿项目 + 多个完整对比案例

- **贯穿项目**：[企业知识库客服助手](projects/customer-support-assistant/README.md)。每章先讲通用方法，再展示它如何应用；它是例子，不是课程边界。
- **专项完整案例**：[硬件巡检终端、校园双边市场、强监管医疗分诊、开源 AI 评测平台](case-library/README.md)。四类均从问题走到退场，可单独做全生命周期项目。
- **对比案例**：[流失预测、发票识别、会议行动助手、内容 Copilot、AI 面试教练](case-library/README.md)。用于快速检验单个方法迁移到预测、多模态、Agent、创作和情绪信任产品时会怎样变化。
- **开源实验**：[真实 GitHub 仓库任务导航](labs/open-source-labs.md)。明确读什么、运行什么、观察什么和提交什么。

## 零基础从这里开始

1. 阅读[开始之前](start-here/00-before-you-start.md)，完成自评并选择“零基础完整路线”“传统 PM 转 AI”或“平台/技术产品路线”。
2. 阅读[产品完整生命周期](start-here/product-lifecycle.md)，先看见全局，再进入局部。
3. 用[术语表](start-here/glossary.md)随查随学，不要求第一次全部背会。
4. 完成[30 分钟第一次体验](start-here/01-first-30-minutes.md)，观察基线而不是急着接模型。
5. 按[12 周学习计划](learning-plan/12-weeks.md)推进，每周提交一个可检查的产出。

## 每章怎样保证“真正学会”

核心概念统一按这条教学链展开：

> 是什么 → 为什么有用 → 何时使用 → 输入是什么 → 怎么做 → 产出什么 → 完整案例 → 对比案例 → 常见误区 → 练习 → 参考答案与评分标准

只有“出现过定义”不算教过；只有“看过客服案例”也不算能迁移。

固定视觉标记：🧭 所在阶段 · 🎯 学习目标 · 🧠 概念 · 🪜 步骤 · 🔍 案例 · 🆚 对比 · ⚠️ 误区 · 📦 产出 · 🛠️ 练习 · ✅ 验收 · 💬 工作/面试检验。

## 实战资产与答案

- [AI 机会评估画布](templates/ai-opportunity-canvas.md)
- [AI PRD](templates/ai-prd.md)
- [评测计划](templates/evaluation-plan.md)
- [风险登记表](templates/risk-register.md)
- [上线检查清单](templates/launch-checklist.md)
- [贯穿项目参考产出](projects/customer-support-assistant/artifacts/)
- [练习、答案与评分说明](exercises/README.md)
- [练习覆盖矩阵](exercises/coverage-matrix.md)
- [全课程问题库（00—19，每题附参考答案）](exercises/question-bank.md)
- [快速自测题与折叠答案](exercises/self-checks.md)
- [第三版 14 项最终审计与验收证据](COURSE-AUDIT.md)

## 学完的最低标准

你应能拿出证据回答：为什么这个问题值得解决；为什么需要或不需要 AI；服务谁又明确不服务谁；如何定义、评测和监控质量；最严重失败是什么；怎样交付、灰度和回滚；用户为何采用、留存和付费；什么时候应该继续投入、转型或退场。

能展示成功 Demo 还不够。完整作品必须同时展示基线、证据、选择、失败、评测、交付、运营和复盘。

> [!IMPORTANT]
> 高质量完成[高级结业项目](docs/19-senior-capstone.md)，可以达到“知识、方法、模拟决策和作品证据已接近高级，只差真实复杂产品经历”的候选人水平；真实高级职级仍需要线上结果、跨团队信用、预算责任、长期运营和事故经验，课程不会虚假替代这些经历。

## 内容版本与外部资料

产品方法和决策框架属于稳定核心；模型、工具、产品案例与行业报告属于动态资源，并标注核验日期。先按问题使用[推荐书与一手资料](resources/books-and-primary-sources.md)，再用[GitHub 资源导航](resources/github-repositories.md)做可复现实验和延伸学习；使用外部内容时遵守原许可证。

## License

原创内容采用 [MIT License](LICENSE)。外部链接内容的版权与许可证归原作者所有。
