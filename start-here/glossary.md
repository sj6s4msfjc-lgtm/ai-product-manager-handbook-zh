# AI 产品经理中英文术语表

> 🧭 **位置**：[课程首页](../README.md) → 术语表 · 深入方法见[概念解释中心](../concepts/README.md)

首次出现统一写作“中文（English，缩写）+ 一句话白话解释”。简单词在正文解释；跨章节复用的词进入本表；包含方法、影响重大决策或容易混淆的词链接到独立页面。

难度：**基础**为所有 PM 必学，**AI 必修**为所有 AI PM 必学，**岗位专项**按平台、数据或技术方向深入。

## 产品、用户与商业

| 中文术语 | English / 缩写 | 一句话白话解释 | 解决什么决策 | 易混概念 | 深入学习 |
|---|---|---|---|---|---|
| 待办任务 | Jobs to Be Done / JTBD | 用户在具体情境下想取得的进展 | 真正要解决什么，而不是做什么功能 | 用户画像、用户故事 | [对比页](../concepts/jtbd-and-persona.md) · 基础 |
| 用户画像 | Persona | 对一类用户的角色、能力、行为和约束的证据化描述 | 为谁设计、招募谁、如何分群 | JTBD、人口统计标签 | [对比页](../concepts/jtbd-and-persona.md) · 基础 |
| 总潜在市场 | Total Addressable Market / TAM | 所有潜在客户都购买时的理论上限 | 方向是否可能足够大 | 市场份额、收入目标 | [市场测算](../concepts/market-sizing.md) · 基础 |
| 可服务市场 | Serviceable Available Market / SAM | 当前能力、地区和法规真正能服务的市场 | 现阶段服务边界在哪里 | TAM、SOM | [市场测算](../concepts/market-sizing.md) · 基础 |
| 可获得市场 | Serviceable Obtainable Market / SOM | 给定时间、渠道和竞争下现实可能获得的市场 | 目标和投入是否现实 | SAM、销售目标 | [市场测算](../concepts/market-sizing.md) · 基础 |
| 最小可行产品 | Minimum Viable Product / MVP | 用最小但完整的方案验证最危险假设 | 先做什么才能学习，而非最少做几个页面 | 原型、首版产品 | [03 机会发现](../docs/03-opportunity-discovery.md) · 基础 |
| 产品需求文档 | Product Requirements Document / PRD | 让团队对问题、范围、流程、验收和边界达成一致 | 怎样把决策转成可交付产品 | 需求池、技术方案 | [AI PRD](../templates/ai-prd.md) · 基础 |
| 北极星指标 | North Star Metric / NSM | 表达产品持续创造用户价值的核心行为或结果 | 团队长期优化什么 | 收入、单次功能点击 | [09 指标商业](../docs/09-metrics-and-business.md) · 基础 |
| 上市策略 | Go-to-Market / GTM | 让目标客户知道、采用、购买并成功使用产品的计划 | 产品如何进入市场 | 营销活动、发布公告 | [09 指标商业](../docs/09-metrics-and-business.md) · 基础 |
| 获客成本 | Customer Acquisition Cost / CAC | 获得一个付费客户平均花多少销售和营销成本 | 增长是否经济可持续 | 单次广告点击成本 | [09 指标商业](../docs/09-metrics-and-business.md) · 基础 |
| 客户终身价值 | Lifetime Value / LTV | 一个客户在关系期内贡献的预期毛利 | 能承受多少获客与服务成本 | 收入、客单价 | [09 指标商业](../docs/09-metrics-and-business.md) · 基础 |
| 激活 | Activation | 用户第一次真正体验到产品核心价值 | 首次价值发生在哪一步 | 注册、首次点击、采用 | [09 指标商业](../docs/09-metrics-and-business.md) · 基础 |
| 采用 | Adoption | 用户把产品能力用于真实任务并纳入工作方式 | 功能是否进入真实使用 | 尝试、激活、留存 | [09 指标商业](../docs/09-metrics-and-business.md) · 基础 |
| 单位经济 | Unit Economics | 按一个客户、订单或成功任务计算收入、可验证节省与完整成本 | 规模扩大后是否仍然可持续 | 模型单次调用成本、总收入 | [09 指标商业](../docs/09-metrics-and-business.md) · 基础 |
| 交易总额 | Gross Merchandise Value / GMV | 一段时间内平台促成交易的商品总价值，不等于平台收入 | 市场交易规模怎样变化 | 收入、贡献毛利 | [双边市场案例](../case-library/two-sided-campus-marketplace.md) · 岗位专项 |
| 抽成率 | Take Rate | 平台从交易总额中取得收入的比例 | 平台怎样从交易中收费 | 毛利率、支付费率 | [双边市场案例](../case-library/two-sided-campus-marketplace.md) · 岗位专项 |
| 流动性 | Marketplace Liquidity | 一侧需求在可接受时间、价格和质量下找到另一侧供给的能力 | 双边市场是否真的“活了” | 注册量、库存量 | [双边市场案例](../case-library/two-sided-campus-marketplace.md) · 岗位专项 |
| 利益相关方 | Stakeholder | 能影响产品或会被产品结果影响的人和组织 | 谁参与、决定、使用、维护或承担风险 | 用户、客户 | [12 业务环境](../docs/12-business-context-and-stakeholders.md) · 基础 |
| 价值链 | Value Chain | 价值、成本、信息与风险如何在多方之间流动 | 产品改变怎样进入业务结果 | 用户旅程 | [12 业务环境](../docs/12-business-context-and-stakeholders.md) · 基础 |
| 产品愿景 | Product Vision | 对目标用户未来更好状态的长期描述 | 长期要创造什么改变 | 公司口号、路线图 | [12 业务环境](../docs/12-business-context-and-stakeholders.md) · 基础 |
| 产品战略 | Product Strategy | 服务谁、解决什么、凭什么赢并明确不做什么 | 有限资源投向哪里 | 愿景、功能清单 | [13 市场战略](../docs/13-market-strategy-and-business-model.md) · 基础 |
| 定位 | Positioning | 相对主要替代方案，在目标用户心中占据的独特价值位置 | 为什么目标用户选择你 | 品牌口号、差异功能 | [13 市场战略](../docs/13-market-strategy-and-business-model.md) · 基础 |
| 商业模式 | Business Model | 谁获得价值、谁付费、怎样收费和承担成本 | 产品如何可持续 | 定价、收入预测 | [13 市场战略](../docs/13-market-strategy-and-business-model.md) · 基础 |
| 目标与关键结果 | Objectives and Key Results / OKR | 用定性目标与可衡量结果对齐阶段性改变 | 一段时间要改变什么结果 | 任务清单、KPI | [13 市场战略](../docs/13-market-strategy-and-business-model.md) · 基础 |
| 路线图 | Roadmap | 围绕结果和机会安排优先级、依赖与学习的计划 | 先验证/交付什么 | 功能排期、项目甘特图 | [13 市场战略](../docs/13-market-strategy-and-business-model.md) · 基础 |
| 细分市场 | Market Segmentation | 按需求、行为、场景、支付或约束把客户分成可讨论的组 | 不同人是否应采用同一战略 | 用户画像、人口统计 | [13 市场战略](../docs/13-market-strategy-and-business-model.md) · 基础 |
| 滩头市场 | Beachhead Market | 资源有限时首先集中打透的窄市场 | 先服务谁才最容易建立证据和能力 | TAM、普通目标客户 | [13 市场战略](../docs/13-market-strategy-and-business-model.md) · 基础 |
| 用户旅程图 | User Journey Map | 按时间展示用户完成任务的步骤、触点、感受与痛点 | 体验在哪一步中断 | 服务蓝图、流程图 | [14 设计交付](../docs/14-product-design-and-delivery.md) · 基础 |
| 服务蓝图 | Service Blueprint | 把用户可见体验与后台人员、流程、系统连接起来 | 复杂服务如何端到端运作 | 用户旅程、系统架构 | [14 设计交付](../docs/14-product-design-and-delivery.md) · 基础 |
| 信息架构 | Information Architecture / IA | 信息的分组、命名、层级、导航与查找方式 | 用户怎样找到并理解内容 | 技术架构、页面布局 | [14 设计交付](../docs/14-product-design-and-delivery.md) · 基础 |
| 用户故事 | User Story | 从角色、目标和价值表达一小块需求 | 为什么需要这个增量 | JTBD、验收标准 | [14 设计交付](../docs/14-product-design-and-delivery.md) · 基础 |
| 验收标准 | Acceptance Criteria | 在明确条件下必须出现的可观察结果 | 怎样判断需求完成 | 测试用例、目标指标 | [14 设计交付](../docs/14-product-design-and-delivery.md) · 基础 |
| 可用性测试 | Usability Testing | 观察目标用户在不被指导时能否完成任务 | 方案是否易懂易用 | 满意度调查、A/B 测试 | [14 设计交付](../docs/14-product-design-and-delivery.md) · 基础 |
| 非功能需求 | Non-functional Requirements / NFR | 规定性能、安全、可用、隐私、容量和恢复等“怎样工作”的要求 | 功能做对以外还要达到什么底线 | 功能需求、技术方案 | [14 设计交付](../docs/14-product-design-and-delivery.md) · 基础 |
| 用户验收测试 | User Acceptance Testing / UAT | 业务代表在近真实环境中确认产品是否可接受上线 | 业务是否愿意承接和使用 | 可用性测试、QA | [14 设计交付](../docs/14-product-design-and-delivery.md) · 基础 |
| 内容治理 | Content Governance | 管理内容创建、审核、版本、权限、更新和退役的责任体系 | 哪些内容可信、由谁维护 | 内容运营、向量库 | [独立页](../concepts/content-governance.md) · 基础 |
| 系统集成 | System Integration | 与账户、订单、权限等真实系统安全交换数据和动作 | 产品能否理解状态并完成闭环 | API、数据导入 | [独立页](../concepts/system-integration.md) · 基础 |

## AI、模型与数据

| 中文术语 | English / 缩写 | 一句话白话解释 | 解决什么决策 | 易混概念 | 深入学习 |
|---|---|---|---|---|---|
| 人工智能 | Artificial Intelligence / AI | 让机器执行通常需要感知、判断、生成或决策的能力总称 | 是否需要智能能力 | 大模型、自动化 | [02 AI 基础](../docs/02-ai-ml-llm-foundations.md) · 基础 |
| 机器学习 | Machine Learning / ML | 从数据学习规律来分类、预测或排序 | 规则不足时能否从历史数据学习 | LLM、统计规则 | [02 AI 基础](../docs/02-ai-ml-llm-foundations.md) · AI 必修 |
| 大语言模型 | Large Language Model / LLM | 基于大量数据训练、擅长理解和生成语言的概率模型 | 是否适合非结构化语言任务 | AI、搜索引擎 | [02 AI 基础](../docs/02-ai-ml-llm-foundations.md) · AI 必修 |
| 词元 | Token | 模型处理文本的基本单位，不完全等于一个字或词 | 上下文、延迟和费用如何估算 | 字数、字符 | [02 AI 基础](../docs/02-ai-ml-llm-foundations.md) · AI 必修 |
| 上下文窗口 | Context Window | 单次请求中模型可接收和输出的信息范围 | 一次能提供多少信息 | 长期记忆、知识库 | [02 AI 基础](../docs/02-ai-ml-llm-foundations.md) · AI 必修 |
| 提示 | Prompt | 给模型的任务、背景、约束、格式和示例 | 怎样稳定配置模型行为 | 用户问题、PRD | [02 AI 基础](../docs/02-ai-ml-llm-foundations.md) · AI 必修 |
| 向量表示 | Embedding | 把内容变成可比较相似度的数字表示 | 是否需要语义检索、聚类或推荐 | 关键词、数据库索引 | [02 AI 基础](../docs/02-ai-ml-llm-foundations.md) · AI 必修 |
| 检索增强生成 | Retrieval-Augmented Generation / RAG | 先找资料，再让模型依据资料回答 | 私有、更新、需引用知识如何进入回答 | 微调、搜索 | [02 AI 基础](../docs/02-ai-ml-llm-foundations.md) · AI 必修 |
| 微调 | Fine-tuning | 用特定样本继续训练模型以稳定行为 | 是否需要改变风格、格式或任务行为 | RAG、Prompt | [02 AI 基础](../docs/02-ai-ml-llm-foundations.md) · 岗位专项 |
| 智能体 | Agent | 模型根据目标动态选择步骤并调用工具 | 是否值得让 AI 承接多步任务 | 工作流、聊天机器人 | [10 进阶系统](../docs/10-advanced-systems.md) · AI 必修 |
| 工作流 | Workflow | 由产品或工程预先定义步骤和分支的执行流程 | 路径可预测时如何稳定自动化 | Agent、业务流程 | [10 进阶系统](../docs/10-advanced-systems.md) · AI 必修 |
| 多模态 | Multimodal | 同一任务中理解或生成文本、图像、语音、视频等多种信息 | 仅文本是否足以完成真实任务 | 计算机视觉、OCR | [10 进阶系统](../docs/10-advanced-systems.md) · AI 必修 |
| 模型路由 | Model Routing | 按任务、风险、质量、成本和延迟把请求分配给不同模型或方案 | 何时用更强/更贵模型 | 随机分流、A/B 测试 | [10 进阶系统](../docs/10-advanced-systems.md) · 岗位专项 |
| 幻觉 | Hallucination | 模型生成流畅但错误或无依据的内容 | 怎样测量、限制并设计失败体验 | 普通事实错误 | [05 Eval](../docs/05-data-and-evaluation.md) · AI 必修 |
| 人在回路 | Human-in-the-Loop / HITL | 人在关键节点确认、修正、审批或接管 | 哪些风险不能交给模型独立处理 | 人工客服、事后抽检 | [00 角色地图](../docs/00-role-and-roadmap.md#人在回路到底是什么) · AI 必修 |
| 模型评测 | Evaluation / Eval | 用代表性样本、规则、阈值和复盘定义“足够好” | 能否上线、怎样定位和改进 | 测试、用户满意度 | [05 Eval](../docs/05-data-and-evaluation.md) · AI 必修 |
| 以模型作评审 | LLM-as-a-Judge | 用另一个模型按规则评价输出 | 人工评审太慢时怎样规模评测 | 真实用户、唯一真值 | [05 Eval](../docs/05-data-and-evaluation.md) · 岗位专项 |
| 大语言模型运营 | Large Language Model Operations / LLMOps | 让模型、提示、知识、工具和评测的变化可测试、发布、观察与回滚 | AI 产品怎样从演示变成长期服务 | 普通部署、模型训练 | [07 交付运营](../docs/07-delivery-and-llmops.md) · AI 必修 |
| 有据性 | Groundedness | 回答中的陈述是否得到给定资料支持 | RAG 是否在有依据地回答 | 正确性、相关性 | [05 Eval](../docs/05-data-and-evaluation.md) · AI 必修 |
| 采样温度 | Temperature | 调节模型在候选输出之间采样随机性的参数 | 同一输入需要多稳定或多发散 | 正确性、事实依据 | [02 AI 基础](../docs/02-ai-ml-llm-foundations.md) · AI 必修 |
| 自然语言处理 | Natural Language Processing / NLP | 让机器分析、理解或生成语言的技术领域 | 文本、语音转写等任务需要什么能力 | LLM、语音识别 | [02 AI 基础](../docs/02-ai-ml-llm-foundations.md) · 岗位专项 |
| 计算机视觉 | Computer Vision / CV | 让机器分析图片或视频的技术领域 | 图片、视频和视觉质检怎样自动处理 | OCR、多模态模型 | [02 AI 基础](../docs/02-ai-ml-llm-foundations.md) · 岗位专项 |
| 分类 | Classification | 为对象预测离散类别或概率 | 识别欺诈、流失、意图等 | 回归、聚类 | [17 传统 AI](../docs/17-traditional-ai-and-decision-products.md) · AI 必修 |
| 回归 | Regression | 预测连续数值 | 估计需求、价格或到达时间 | 分类、因果回归 | [17 传统 AI](../docs/17-traditional-ai-and-decision-products.md) · 岗位专项 |
| 排序 | Ranking | 根据相关性和目标给候选项安排顺序 | 搜索/推荐先展示什么 | 分类、召回 | [17 传统 AI](../docs/17-traditional-ai-and-decision-products.md) · 岗位专项 |
| 数据漂移 | Data Drift | 线上输入分布相对训练或评测数据发生变化 | 模型是否仍适应真实数据 | 概念漂移、模型版本变化 | [17 传统 AI](../docs/17-traditional-ai-and-decision-products.md) · AI 必修 |
| 概念漂移 | Concept Drift | 输入与真实结果之间的关系随时间变化 | 旧模型规律是否失效 | 数据漂移 | [17 传统 AI](../docs/17-traditional-ai-and-decision-products.md) · 岗位专项 |
| 多租户 | Multi-tenancy | 多个组织共享平台但数据、配置、性能和账单隔离 | 平台怎样安全规模化 | 多用户、权限组 | [18 平台领导力](../docs/18-platform-portfolio-and-leadership.md) · 岗位专项 |
| 数据泄漏 | Data Leakage | 训练或评估时使用了真实预测时不可能提前知道的信息 | 离线高分是否可信 | 隐私泄露、数据漂移 | [17 传统 AI](../docs/17-traditional-ai-and-decision-products.md) · AI 必修 |
| 过拟合 | Overfitting | 模型记住训练样本细节却不能适应新数据 | 泛化表现是否可靠 | 数据泄漏、漂移 | [17 传统 AI](../docs/17-traditional-ai-and-decision-products.md) · AI 必修 |
| 概率校准 | Calibration | 预测为某概率的一组样本，真实发生比例是否接近该概率 | 风险阈值和资源怎样配置 | 准确率、排序能力 | [17 传统 AI](../docs/17-traditional-ai-and-decision-products.md) · 岗位专项 |
| 聚类 | Clustering | 在没有标签时按相似性分组以探索结构 | 是否存在值得研究的群体 | 用户画像、分类 | [17 传统 AI](../docs/17-traditional-ai-and-decision-products.md) · 岗位专项 |
| 时间序列 | Time Series | 按时间顺序建模趋势、季节和变化 | 需求、库存或容量怎样预测 | 普通回归、前后对比 | [17 传统 AI](../docs/17-traditional-ai-and-decision-products.md) · 岗位专项 |
| 增量模型 | Uplift Modeling | 预测干预相对不干预带来的额外变化 | 应把干预给谁 | 流失预测、因果推断 | [17 传统 AI](../docs/17-traditional-ai-and-decision-products.md) · 岗位专项 |
| 可解释性 | Explainability | 向不同角色说明模型依据、限制与不确定性 | 结果怎样被理解、复核和申诉 | 透明度、展示权重 | [17 传统 AI](../docs/17-traditional-ai-and-decision-products.md) · 岗位专项 |

## 指标、实验、工程与治理

| 中文术语 | English / 缩写 | 一句话白话解释 | 解决什么决策 | 易混概念 | 深入学习 |
|---|---|---|---|---|---|
| 精确率 | Precision | 被系统判为正例的结果中有多少是真的 | 误报代价高时阈值怎样设 | 准确率、召回率 | [05 Eval](../docs/05-data-and-evaluation.md) · AI 必修 |
| 召回率 | Recall | 所有真实正例中系统找出了多少 | 漏报代价高时阈值怎样设 | 精确率、检索 Recall | [05 Eval](../docs/05-data-and-evaluation.md) · AI 必修 |
| A/B 测试 | A/B Test | 随机把可比用户分到不同方案以估计因果效果 | 改动是否真正导致指标变化 | 前后对比、灰度发布 | [05 Eval](../docs/05-data-and-evaluation.md) · 基础 |
| 统计功效 | Statistical Power | 真实存在目标大小的效果时，实验能够发现它的概率 | 样本是否足以支持决策 | 显著性、效果大小 | [15 数据实验](../docs/15-product-analytics-and-experimentation.md) · 进阶 |
| 最小可检测效应 | Minimum Detectable Effect / MDE | 实验设计时希望可靠发现的最小效果 | 多小的改善仍值得发现和投入 | 实际效果、目标值 | [15 数据实验](../docs/15-product-analytics-and-experimentation.md) · 进阶 |
| 随机单位 | Unit of Randomization | 被整体分到实验组或对照组的对象，如用户、组织或城市 | 怎样避免串组和相互影响 | 分析单位、样本量 | [15 数据实验](../docs/15-product-analytics-and-experimentation.md) · 进阶 |
| 应用程序接口 | Application Programming Interface / API | 系统之间按约定请求数据或动作的接口 | 怎样与外部系统形成闭环 | SDK、系统集成 | [系统集成](../concepts/system-integration.md) · 基础 |
| 软件开发工具包 | Software Development Kit / SDK | 帮助开发者更容易接入 API 的代码和工具集合 | 怎样降低集成成本 | API、代码示例 | [产品类型分支](product-type-branches.md) · 岗位专项 |
| 延迟 | Latency | 从请求发出到结果返回的时间 | 体验和架构是否可接受 | 吞吐量、模型速度 | [07 交付运营](../docs/07-delivery-and-llmops.md) · AI 必修 |
| 第 95 百分位延迟 | P95 Latency | 95% 请求都不超过的延迟，暴露慢请求体验 | 不能只看平均值时怎样定门槛 | 平均延迟 | [07 交付运营](../docs/07-delivery-and-llmops.md) · 岗位专项 |
| 服务等级目标 | Service Level Objective / SLO | 团队承诺追求的可用性、延迟等服务目标 | “稳定”怎样成为可运营标准 | SLA、普通指标 | [07 交付运营](../docs/07-delivery-and-llmops.md) · 岗位专项 |
| 服务等级指标 | Service Level Indicator / SLI | 用来实际测量服务表现的数值，如可用率、延迟或任务成功率 | SLO 具体用什么数据判断 | SLO、业务目标 | [07 交付运营](../docs/07-delivery-and-llmops.md) · 岗位专项 |
| 链路追踪 | Trace | 一次请求经过检索、模型和工具等组件的完整记录 | 错误发生在哪一层 | 普通日志、埋点 | [07 交付运营](../docs/07-delivery-and-llmops.md) · 岗位专项 |
| 护栏 | Guardrail | 对输入、输出、权限和执行设置的系统限制 | 怎样降低越权与有害输出 | Prompt、内容过滤 | [08 安全治理](../docs/08-safety-governance.md) · AI 必修 |
| 数据保护影响评估 | Data Protection Impact Assessment / DPIA | 在高风险个人数据处理前系统说明必要性、数据流、风险和缓解措施 | 数据处理是否可在可控风险下开展 | 普通隐私政策、风险登记 | [08 安全治理](../docs/08-safety-governance.md) · 岗位专项 |
| 功能开关 | Feature Flag | 不重新部署即可为特定用户开启或关闭功能 | 怎样灰度、暂停、实验和回滚 | 配置项、发布版本 | [07 交付运营](../docs/07-delivery-and-llmops.md) · 基础 |
| 评分量表 | Rubric | 把主观质量拆成明确维度、等级和示例的评分规则 | “好不好”怎样变得可评、可校准 | 单一分数、个人感觉 | [05 Eval](../docs/05-data-and-evaluation.md) · AI 必修 |
| 基线 | Baseline | 在采用新方案前可重复测量的当前表现或简单对照方案 | 新方案是否真的带来增量 | 目标值、行业平均 | [05 Eval](../docs/05-data-and-evaluation.md) · 基础 |
| 责任人 | Owner | 对一项内容、指标、风险或决策最终负责并推动闭环的人 | 出问题时谁维护、审批和响应 | 参与者、执行人 | [08 安全治理](../docs/08-safety-governance.md) · 基础 |
| 用户体验 | User Experience / UX | 用户完成任务时对可用性、理解、控制、信任和感受的整体体验 | 产品是否让用户有效且安心地完成任务 | 界面美观、用户满意度 | [06 AI 体验](../docs/06-ai-ux.md) · 基础 |
| 漏斗 | Funnel | 按顺序观察用户在关键步骤的进入与流失 | 哪一步阻碍转化 | 用户路径、留存 | [15 数据实验](../docs/15-product-analytics-and-experimentation.md) · 基础 |
| 留存 | Retention | 一批用户之后是否持续回来获得核心价值 | 产品是否有重复价值 | 活跃、复购 | [15 数据实验](../docs/15-product-analytics-and-experimentation.md) · 基础 |
| 队列分析 | Cohort Analysis | 按共同起点、版本或特征分组比较后续表现 | 平均数下哪些群体不同 | 用户分群、A/B | [15 数据实验](../docs/15-product-analytics-and-experimentation.md) · 基础 |
| 统计显著性 | Statistical Significance | 观察到的差异在“无真实效果”假设下是否足够少见 | 实验差异是否可能只是随机波动 | 业务显著性、效果大小 | [15 数据实验](../docs/15-product-analytics-and-experimentation.md) · 基础 |
| 置信区间 | Confidence Interval | 由抽样方法得到的效果范围，用来表达估计不确定性 | 效果可能有多大 | 概率区间、p 值 | [15 数据实验](../docs/15-product-analytics-and-experimentation.md) · 基础 |
| 因果关系 | Causality | 一个改变确实导致另一个结果改变 | 改动是否真正产生效果 | 相关性、前后对比 | [15 数据实验](../docs/15-product-analytics-and-experimentation.md) · 基础 |
| 客户成功 | Customer Success / CS | 主动帮助客户持续获得承诺业务结果 | B2B 如何采用、续费和扩张 | 客服、实施 | [16 GTM](../docs/16-gtm-growth-and-customer-success.md) · 基础 |
| 净收入留存 | Net Revenue Retention / NRR | 同一批客户续费、扩张和流失后的收入保留比例 | B2B 存量客户价值是否增长 | 客户留存率、毛收入留存 | [16 GTM](../docs/16-gtm-growth-and-customer-success.md) · 基础 |
| 开发者体验 | Developer Experience / DX | 开发者从理解、接入、调试到运营平台的整体体验 | API/平台是否容易可靠使用 | API 功能、用户体验 | [18 平台领导力](../docs/18-platform-portfolio-and-leadership.md) · 岗位专项 |
| 限流 | Rate Limit | 限制单位时间请求量以保护系统和公平使用 | 突发流量怎样不拖垮平台 | 配额、并发数 | [18 平台领导力](../docs/18-platform-portfolio-and-leadership.md) · 岗位专项 |
| 配额 | Quota | 限制一个周期可消费的总资源 | 预算与资源怎样分配 | 限流、价格套餐 | [18 平台领导力](../docs/18-platform-portfolio-and-leadership.md) · 岗位专项 |
| 恢复时间目标 | Recovery Time Objective / RTO | 事故后服务最多可中断多久 | 恢复速度怎样定目标 | SLO、RPO | [18 平台领导力](../docs/18-platform-portfolio-and-leadership.md) · 岗位专项 |
| 恢复点目标 | Recovery Point Objective / RPO | 事故中最多可接受丢失多少时间范围的数据 | 备份频率怎样定 | RTO、数据保留期 | [18 平台领导力](../docs/18-platform-portfolio-and-leadership.md) · 岗位专项 |
| 错误预算 | Error Budget | 在 SLO 允许范围内可承受的不可靠额度 | 何时继续发布、何时优先修稳定性 | 故障次数、成本预算 | [07 交付运营](../docs/07-delivery-and-llmops.md) · 岗位专项 |
| 熔断器 | Circuit Breaker | 下游持续失败时暂时停止调用并走降级路径 | 如何防止故障级联 | 限流、重试 | [07 交付运营](../docs/07-delivery-and-llmops.md) · 岗位专项 |
| 数据结构契约 | Schema | 对字段、类型、必填和版本的明确约定 | 系统怎样稳定交换数据 | 页面格式、数据库本身 | [07 交付运营](../docs/07-delivery-and-llmops.md) · 岗位专项 |
| 总拥有成本 | Total Cost of Ownership / TCO | 获取、集成、运行、支持、迁移和退出的全周期成本 | Build 还是 Buy | 采购价、开发报价 | [18 平台领导力](../docs/18-platform-portfolio-and-leadership.md) · 岗位专项 |
| 损益 | Profit and Loss / P&L | 一段周期的收入、成本与利润责任 | 产品是否可持续经营 | 收入、预算 | [18 平台领导力](../docs/18-platform-portfolio-and-leadership.md) · 岗位专项 |
| 变更管理 | Change Management | 帮助组织从旧流程迁移到新流程并调整责任、能力和激励 | 怎样让采用真正发生 | 发布通知、客户支持 | [16 GTM](../docs/16-gtm-growth-and-customer-success.md) · 基础 |
| 无责复盘 | Blameless Postmortem | 事故后分析系统为何允许错误发生和扩大，不把根因停在人为失误 | 怎样防止同类事故再次发生 | 追责、普通项目总结 | [18 平台领导力](../docs/18-platform-portfolio-and-leadership.md) · 进阶 |
| 纠正与预防措施 | Corrective and Preventive Action / CAPA | 纠正已发生问题、消除根因并验证预防复发的受控闭环 | 高风险质量问题怎样真正关闭 | 临时修复、事故复盘 | [强监管案例](../case-library/regulated-medical-triage.md) · 岗位专项 |
| 语义化版本 | Semantic Versioning / SemVer | 用主版本、次版本、修订号表达破坏性变化、兼容功能和修复 | 用户怎样判断升级风险 | 发布编号、日期版本 | [开源案例](../case-library/open-source-ai-eval-platform.md) · 岗位专项 |
| 软件物料清单 | Software Bill of Materials / SBOM | 列出软件制品包含的组件、版本和依赖 | 漏洞影响哪些制品和用户 | 硬件 BOM、依赖锁文件 | [开源案例](../case-library/open-source-ai-eval-platform.md) · 岗位专项 |
| 设计提案 | Request for Comments / RFC | 对重要公共接口或治理变化公开征求意见并记录决定 | 重大变更怎样透明决策 | 普通需求、议题讨论 | [开源案例](../case-library/open-source-ai-eval-platform.md) · 岗位专项 |

## 零基础还会遇到的常用缩写

这些词不一定需要独立页面，但首次使用时仍应给出中英文或白话解释。

| 缩写 | 英文与中文 | 在产品工作中的用途 |
|---|---|---|
| B2C | Business-to-Consumer，面向个人消费者 | 使用者和付费者经常是个人，强调自助体验、增长与留存 |
| B2B | Business-to-Business，面向企业 | 使用者、购买者和审批者常常分离，涉及采购、实施和续约 |
| OCR | Optical Character Recognition，光学字符识别 | 从图片或扫描件识别文字，常用于票据和文档数字化 |
| BOM | Bill of Materials，物料清单 | 硬件产品记录部件、数量与成本，是供应链和制造基础 |
| ACL | Access Control List，访问控制列表 | 规定谁可以访问哪些数据或资源 |
| SLA | Service Level Agreement，服务等级协议 | 对客户作出的服务承诺；SLO 是团队内部追求的目标 |
| CI | Continuous Integration，持续集成 | 代码或配置变化后自动构建和测试，减少回归风险 |
| SQL | Structured Query Language，结构化查询语言 | 从关系数据库查询和汇总产品数据 |
| HTML | HyperText Markup Language，超文本标记语言 | 网页内容结构；模型输出不可未经处理直接当 HTML 执行 |
| CSV | Comma-Separated Values，逗号分隔值文件 | 用表格形式交换数据，本课程 Eval 样本使用这一格式 |
| PDF | Portable Document Format，便携式文档格式 | 常见固定版式文档；解析和多模态产品需要处理版面与扫描内容 |
| DAU | Daily Active Users，日活跃用户数 | 衡量每天达到“活跃”定义的用户；活跃定义必须与价值相关 |
| F1 | F1 Score，精确率与召回率的调和平均 | 需要同时兼顾误报和漏报时的综合指标，不替代业务权衡 |
| P50/P95/P99 | 第 50/95/99 百分位 | 观察典型、慢和极慢请求，避免平均值掩盖尾部体验 |
| RICE | Reach、Impact、Confidence、Effort | 用覆盖、影响、信心和投入显式比较优先级假设 |
| ICE | Impact、Confidence、Ease | 更轻量的影响、信心、易实现度排序方法 |
| STAR-A | Situation、Task、Action、Result、Afterthought | 用情境、任务、行动、结果和复盘表达真实项目经历 |
| ROI | Return on Investment，投资回报 | 比较投入与可归因收益，需注明周期、风险和假设 |
| KPI | Key Performance Indicator，关键绩效指标 | 持续监控重要结果，不等于 OKR 或任务数量 |
| KR | Key Result，关键结果 | OKR 中衡量目标是否取得进展的结果，不应写成功能交付 |
| PLG | Product-Led Growth，产品驱动增长 | 依靠产品体验完成获客、激活、扩散和付费转换 |
| AARRR | Acquisition、Activation、Retention、Revenue、Referral | 从获客到推荐观察增长闭环 |
| PoC | Proof of Concept，概念验证 | 用有限范围证明技术或业务关键点可行，不等于可上线产品 |
| CTR | Click-Through Rate，点击率 | 曝光后发生点击的比例，不能单独代表长期价值 |
| AUC | Area Under the ROC Curve，ROC 曲线下面积 | 衡量分类模型跨阈值的区分能力，不直接给出业务阈值 |
| MAE/RMSE | Mean Absolute Error / Root Mean Squared Error，平均绝对误差/均方根误差 | 衡量连续预测误差，RMSE 对大误差更敏感 |
| NDCG/MRR | Normalized Discounted Cumulative Gain / Mean Reciprocal Rank | 衡量排序质量，分别关注整体前列相关性和首个相关结果位置 |
| SSO | Single Sign-On，单点登录 | 用户通过统一身份系统登录，是企业权限集成的基础 |
| DPA | Data Processing Agreement，数据处理协议 | 约定个人数据处理目的、责任、保护与子处理方 |
| RACI/DACI | Responsible/Accountable/Consulted/Informed；Driver/Approver/Contributors/Informed | 明确执行、负责、决策、协作和知会角色 |
| EVT/DVT/PVT | Engineering/Design/Production Validation Test，工程/设计/生产验证测试 | 硬件从“能工作”到“满足需求”再到“可稳定制造”的阶段门 |

## 最常混淆的八组概念

1. **问题 vs 方案**：找不到可信步骤是问题；做 AI 助手是方案。
2. **JTBD vs 用户画像**：前者描述情境中的进展，后者描述一类人及其约束。
3. **MVP vs 残缺首版**：MVP 为验证假设而完整；缺少安全底线不叫最小。
4. **RAG vs 微调**：前者把可更新知识放入上下文，后者改变模型行为，不能互相简单替代。
5. **工作流 vs Agent**：前者路径预先定义，后者由模型动态决定步骤。
6. **模型质量 vs 产品成功**：答案正确不保证用户完成任务、信任并持续使用。
7. **灰度发布 vs A/B 测试**：灰度控制风险，A/B 需要可比随机分组来估计因果效果。
8. **自动化 vs 智能化**：高风险任务可能适合建议或草稿，而不是自动执行。

---

⬅️ [开始之前](00-before-you-start.md) · 🗺️ [课程首页](../README.md) · ➡️ [产品完整生命周期](product-lifecycle.md)
