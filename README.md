# AI 产品经理全栈知识库（中文）

一套从零基础到能独立定义、验证、交付和运营 AI 产品的开源学习手册。

> “全部知识”不等于收藏全部链接。本仓库用 AI 产品完整生命周期组织知识：发现真实问题 → 判断 AI 适配度 → 设计数据与模型方案 → 建立评测 → 交付与上线 → 安全治理 → 增长和商业化。

## 适合谁

- 想转型 AI 产品经理的传统产品、运营、设计、咨询、研发人员
- 正在做 Copilot、RAG、Agent、多模态或预测类产品的产品经理
- 需要准备 AI 产品面试、作品集和案例分析的人
- 创业者、业务负责人和需要与算法团队协作的人

不要求先学高等数学或成为算法工程师。你需要达到的是“能做产品决策的技术理解”：知道能力边界、关键变量、成本、风险、评测方法，以及什么时候应该让工程或算法专家介入。

## 一张图看懂能力结构

| 能力层 | 你要回答的问题 | 关键产出 |
|---|---|---|
| 产品基本功 | 为谁解决什么问题，为什么现在做？ | 用户研究、机会地图、PRD、路线图 |
| AI 技术判断 | AI 是否必要，选规则/传统 ML/LLM/RAG/Agent？ | 方案树、数据需求、可行性假设 |
| 体验与评测 | 非确定性结果怎样才算“足够好”？ | Eval 数据集、评分标准、兜底体验 |
| 工程与交付 | 如何稳定、快速、可观测、可回滚？ | SLO、成本预算、监控与发布计划 |
| 治理与商业 | 如何安全合规并形成持续价值？ | 风险登记、KPI、单位经济模型 |

## 推荐阅读顺序

1. [角色与学习地图](docs/00-role-and-roadmap.md)
2. [产品管理基本功](docs/01-product-fundamentals.md)
3. [AI、机器学习与大模型基础](docs/02-ai-ml-llm-foundations.md)
4. [AI 机会发现与可行性判断](docs/03-opportunity-discovery.md)
5. [AI 产品方案设计](docs/04-solution-design.md)
6. [数据、实验与 AI 评测](docs/05-data-and-evaluation.md)
7. [AI 体验设计](docs/06-ai-ux.md)
8. [交付、LLMOps 与运营](docs/07-delivery-and-llmops.md)
9. [安全、隐私与负责任 AI](docs/08-safety-governance.md)
10. [指标、增长与商业化](docs/09-metrics-and-business.md)
11. [RAG、Agent 与多模态进阶](docs/10-advanced-systems.md)
12. [作品集与面试](docs/11-portfolio-and-interview.md)

如果目标是快速转型，直接执行 [12 周学习与实战计划](learning-plan/12-weeks.md)。

## 实战模板

- [AI 机会评估画布](templates/ai-opportunity-canvas.md)
- [AI PRD](templates/ai-prd.md)
- [评测计划](templates/evaluation-plan.md)
- [风险登记表](templates/risk-register.md)
- [上线检查清单](templates/launch-checklist.md)

## AI 产品经理的最小闭环

1. 从高频、高价值、当前体验差的问题出发，不从“必须用 AI”出发。
2. 写清用户任务、成功结果、失败代价和人工基线。
3. 用最便宜的方法验证价值：人工服务、提示词原型或小样本数据。
4. 建立代表真实流量的 Eval 集，再比较模型和架构。
5. 同时优化质量、延迟、成本、安全与可解释性，而非只看 Demo。
6. 小流量上线，保留人工确认、拒答、降级和回滚路径。
7. 把线上失败样本送回评测集，形成“分析—测量—改进”飞轮。

## 精选 GitHub 原始资料

本仓库是原创结构化整理。底层学习资料来自 Microsoft、OpenAI、DAIR.AI、OWASP 等公开仓库，以及优秀的产品管理资源库。完整说明、适用阶段和选择理由见 [GitHub 资源导航](resources/github-repositories.md)。使用外部材料时请遵守各自许可证。

## 维护原则

- 优先官方文档、原始仓库和可复现案例
- 区分稳定原则与快速变化的工具清单
- 每个技术概念必须能落到产品决策、指标或风险上
- 不把提示词技巧当作完整的 AI 产品方法论
- 不承诺“零幻觉”；通过评测、约束与体验设计管理风险

## License

本仓库原创内容采用 [MIT License](LICENSE)。外部链接内容版权与许可证归原作者所有。
