# AI 产品经理全栈课程（中文）｜第三版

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

| 生命周期阶段 | 要回答的决策 | 学习入口 | 最低产出 |
|---|---|---|---|
| 0. 全景与起点 | PM 到底负责什么，我从哪里开始？ | [00 角色与地图](docs/00-role-and-roadmap.md) | 起点自评、学习路线 |
| 1. 业务、用户与问题 | 谁在什么场景遇到什么障碍？ | [01 产品基本功](docs/01-product-fundamentals.md) | 证据表、问题陈述、JTBD |
| 2. 技术与机会判断 | 值不值得做，是否需要 AI？ | [02 AI 基础](docs/02-ai-ml-llm-foundations.md) · [03 机会发现](docs/03-opportunity-discovery.md) | 市场模型、机会画布、AI 适配判断 |
| 3. 策略、方案与验证 | 服务谁、做什么、不做什么，方案可行吗？ | [04 方案设计](docs/04-solution-design.md) · [06 AI 体验](docs/06-ai-ux.md) | 策略页、原型、AI PRD |
| 4. 数据、评测与实验 | 怎样定义“足够好”，怎样证明改进来自方案？ | [05 数据与评测](docs/05-data-and-evaluation.md) | 指标树、埋点、Eval、实验计划 |
| 5. 交付、测试与发布 | 怎样稳定上线、验收、回滚和协作？ | [07 交付与 LLMOps](docs/07-delivery-and-llmops.md) · [08 安全治理](docs/08-safety-governance.md) | 发布计划、验收清单、风险登记 |
| 6. 采用、增长与商业化 | 用户为什么采用、留下和付费？ | [09 指标与商业](docs/09-metrics-and-business.md) | GTM、增长漏斗、单位经济 |
| 7. 运营、迭代与退场 | 如何监控、修复、扩张、转型或结束？ | [07 交付与 LLMOps](docs/07-delivery-and-llmops.md) · [10 进阶系统](docs/10-advanced-systems.md) | 运营机制、复盘、退场计划 |
| 8. 能力证明 | 怎样把过程变成可信作品集和工作表达？ | [11 作品集与面试](docs/11-portfolio-and-interview.md) | 完整案例、STAR 复盘 |

### 支线：通用概念与岗位专项

- [概念解释中心](concepts/README.md)：内容治理、系统集成、JTBD 与用户画像、TAM/SAM/SOM 等需要展开的概念。
- [中英文术语与易混概念](start-here/glossary.md)：统一首次出现格式、缩写和深入学习链接。
- [三类 AI PM](docs/00-role-and-roadmap.md#三类-ai-pm哪些相同哪些不同)：AI 功能型、AI 原生应用型、AI 平台型。
- [进阶系统](docs/10-advanced-systems.md)：RAG、Agent、多模态、路由、平台与自建模型，只在岗位需要时深入。

### 实战：一条贯穿项目 + 多个完整对比案例

- **贯穿项目**：[企业知识库客服助手](projects/customer-support-assistant/README.md)。每章先讲通用方法，再展示它如何应用；它是例子，不是课程边界。
- **对比案例**：[流失预测、发票识别、会议行动助手、内容 Copilot、AI 面试教练](case-library/README.md)。用于检验同一方法迁移到预测、多模态、Agent、创作和情绪信任产品时会怎样变化。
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
- [全课程自测题与折叠答案](exercises/self-checks.md)

## 学完的最低标准

你应能拿出证据回答：为什么这个问题值得解决；为什么需要或不需要 AI；服务谁又明确不服务谁；如何定义、评测和监控质量；最严重失败是什么；怎样交付、灰度和回滚；用户为何采用、留存和付费；什么时候应该继续投入、转型或退场。

能展示成功 Demo 还不够。完整作品必须同时展示基线、证据、选择、失败、评测、交付、运营和复盘。

## 内容版本与外部资料

产品方法和决策框架属于稳定核心；模型、工具、产品案例与行业报告属于动态资源，并标注核验日期。先按问题使用[推荐书与一手资料](resources/books-and-primary-sources.md)，再用[GitHub 资源导航](resources/github-repositories.md)做可复现实验和延伸学习；使用外部内容时遵守原许可证。

## License

原创内容采用 [MIT License](LICENSE)。外部链接内容的版权与许可证归原作者所有。
