# AI 产品经理全栈课程（中文）

一套从零基础到能定义、验证、交付和运营 AI 产品的项目制开源课程。

第一版解决“应该学什么”；第二版进一步解决“为什么、怎么做、做成什么样”。每个核心知识点采用同一教学闭环：

> 真实场景 → 原始证据 → 分析过程 → 方法解释 → 正反例 → 速查卡 → 练习 → 参考答案 → 项目应用 → 换场景迁移

## 你会完成什么

课程使用“一条主线 + 多个对比案例”：

- **贯穿项目**：[企业知识库客服助手](projects/customer-support-assistant/README.md)。从问题发现开始，依次完成搜索基线、AI 方案、Eval、安全、上线和商业分析，最终形成作品集。
- **对比案例**：[AI 面试教练、流失预测、发票识别、会议行动助手和内容 Copilot](case-library/README.md)，用于理解不同产品类型的决策差异。
- **真实开源实验**：[Microsoft、OpenAI、Promptfoo、OWASP 等仓库的任务化导航](labs/open-source-labs.md)，明确读什么、运行什么、提交什么，而不是只堆链接。

## 零基础从这里开始

1. 阅读[开始之前](start-here/00-before-you-start.md)，选择无代码或轻代码路线。
2. 用[术语表](start-here/glossary.md)查概念，不要求第一次全部背会。
3. 完成[30 分钟第一次体验](start-here/01-first-30-minutes.md)，先看到搜索基线如何工作。
4. 按[12 周学习计划](learning-plan/12-weeks.md)推进，每周都产生项目文件。

不要求高等数学，也不要求从零训练模型。轻代码路线需要能复制命令、修改文本和运行 Python；无代码路线可用表格、聊天模型和人工评审完成主要产品训练。

## 课程地图

| 阶段 | 核心问题 | 章节 | 项目产出 |
|---|---|---|---|
| 认识角色 | AI PM 多负责什么？ | [00 角色与地图](docs/00-role-and-roadmap.md) | 能力自评 |
| 找对问题 | 为谁解决什么问题？ | [01 产品基本功](docs/01-product-fundamentals.md) | 访谈分析、问题陈述、细分、JTBD、市场模型 |
| 做技术判断 | 规则、ML、LLM、RAG、Agent 怎么选？ | [02 AI 基础](docs/02-ai-ml-llm-foundations.md) | 方案树和失败样本 |
| 判断机会 | 值得做、能做、该不该做吗？ | [03 机会发现](docs/03-opportunity-discovery.md) | 机会画布和实验 |
| 设计产品 | 正常和失败流程是什么？ | [04 方案设计](docs/04-solution-design.md) | AI PRD |
| 定义“好” | 非确定性结果如何验收？ | [05 数据与评测](docs/05-data-and-evaluation.md) | Eval 集和评测报告 |
| 设计信任 | 用户何时信、何时检查？ | [06 AI 体验](docs/06-ai-ux.md) | 失败与接管体验 |
| 交付运营 | 如何稳定、可观测、可回滚？ | [07 LLMOps](docs/07-delivery-and-llmops.md) | SLO、监控和灰度方案 |
| 管理风险 | 如何保护用户与组织？ | [08 安全治理](docs/08-safety-governance.md) | 风险登记和红队样本 |
| 形成价值 | 指标、成本和定价如何连接？ | [09 指标商业](docs/09-metrics-and-business.md) | 指标树和单位经济 |
| 理解进阶 | RAG、Agent、多模态何时值得？ | [10 进阶系统](docs/10-advanced-systems.md) | 架构对比 |
| 展示能力 | 如何形成可信作品集？ | [11 作品集面试](docs/11-portfolio-and-interview.md) | 完整案例 |

## 实战资产

- [AI 机会评估画布](templates/ai-opportunity-canvas.md)
- [AI PRD](templates/ai-prd.md)
- [评测计划](templates/evaluation-plan.md)
- [风险登记表](templates/risk-register.md)
- [上线检查清单](templates/launch-checklist.md)
- [填写完成的参考产出](projects/customer-support-assistant/artifacts/)
- [练习与参考答案](exercises/README.md)
- [全课程自测题与答案](exercises/self-checks.md)

## 本课程如何使用开源内容

正文和项目为原创教学内容；外部仓库用于可复现实验和延伸学习。课程不复制第三方内容，使用时遵守各仓库许可证。完整资源评级见[GitHub 资源导航](resources/github-repositories.md)。

## 学完的最低标准

你应能拿出证据回答：为什么这个问题值得解决、为什么需要或不需要 AI、如何定义质量、最严重失败是什么、怎样灰度和回滚、单位经济是否成立。能展示一个成功 Demo 还不够；还要展示基线、失败、评测、取舍和复盘。

## License

原创内容采用 [MIT License](LICENSE)。外部链接内容版权与许可证归原作者所有。
