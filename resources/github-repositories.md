# GitHub 资源导航与筛选说明

最后核验：2026-07-19。

## 优先级说明

- **主线**：值得系统学习，可直接支撑 AI 产品工作。
- **专题**：针对某个关键能力查漏补缺。
- **索引**：适合发现资源，不建议从头刷完。

仓库活跃度、内容和许可证会变化，使用前应再次查看 README、最近提交和 LICENSE。

## 产品管理基本功

| 仓库 | 优先级 | 为什么选 | 建议学习内容 |
|---|---|---|---|
| [dend/awesome-product-management](https://github.com/dend/awesome-product-management) | 索引 | 经典产品管理资源集合 | 用户研究、战略、路线图、指标、职业发展 |
| [ProductHired/open-product-management](https://github.com/ProductHired/open-product-management) | 索引 | 面向技术人员的开放产品管理建议 | PM 基础框架、职业与实践资源 |
| [TeneikaAskew/productmanagementroadmap](https://github.com/TeneikaAskew/productmanagementroadmap) | 专题 | 转型产品经理的路线资源 | 入门顺序、数据分析、A/B 测试 |
| [deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills) | 专题 | 更偏可复用的产品技能单元 | 发现、决策、沟通和交付技能 |

## AI 与生成式 AI 基础

| 仓库 | 优先级 | 为什么选 | 建议学习内容 |
|---|---|---|---|
| [microsoft/AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) | 主线 | Microsoft 的 AI 基础课程 | ML/CV/NLP 基本概念与责任 AI |
| [microsoft/ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners) | 专题 | 用项目理解传统机器学习 | 分类、回归、聚类、时间序列 |
| [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) | 主线 | 生成式 AI 的系统入门课程 | LLM、提示词、RAG、Agent、应用构建 |
| [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) | 进阶 | Agent 系统化入门 | 工具使用、编排、记忆、多 Agent |
| [openai/openai-cookbook](https://github.com/openai/openai-cookbook) | 主线 | 官方、可运行的应用案例 | API、结构化输出、RAG、评测与可靠性 |
| [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | 专题 | 提示工程概念和论文索引完整 | 提示模式、局限、RAG 与 Agent |

## 应用架构与原型

| 仓库 | 优先级 | 为什么选 | 建议学习内容 |
|---|---|---|---|
| [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) | 案例 | 覆盖 RAG、Agent、多模态应用案例 | 拆产品流程，不要直接照搬到生产 |
| [Danielskry/Awesome-RAG](https://github.com/Danielskry/Awesome-RAG) | 索引 | RAG 架构、工具、指标导航 | 检索、切分、向量库、评测 |
| [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | 参考 | 常见 LLM 应用编排框架 | 理解组件边界，不要求 PM 掌握源码 |
| [run-llama/llama_index](https://github.com/run-llama/llama_index) | 参考 | 数据接入和 RAG 生态成熟 | 数据连接、索引、检索、Agent |

## 评测、可观测与生产化

| 仓库 | 优先级 | 为什么选 | 建议学习内容 |
|---|---|---|---|
| [openai/evals](https://github.com/openai/evals) | 概念 | 理解可复现评测的结构 | 测试样本、评分器、回归比较 |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | 实战 | 提示、模型和 RAG 的测试框架 | 测试矩阵、断言、红队、CI |
| [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) | 专题 | RAG 评测常用框架（当前规范仓库） | 忠实度、答案相关性、检索质量 |
| [langfuse/langfuse](https://github.com/langfuse/langfuse) | 生产 | LLM 可观测、提示管理和评测 | Trace、成本、延迟、线上数据集 |
| [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix) | 生产 | AI 可观测与评测 | Tracing、漂移、错误分析 |
| [evidentlyai/evidently](https://github.com/evidentlyai/evidently) | 生产 | ML/LLM 质量监控 | 数据漂移、质量报表、监控 |

## 安全、隐私与负责任 AI

| 仓库 | 优先级 | 为什么选 | 建议学习内容 |
|---|---|---|---|
| [OWASP/www-project-top-10-for-large-language-model-applications](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) | 主线 | LLM 应用安全的核心风险清单 | 提示注入、数据泄漏、过度授权、供应链 |
| [microsoft/responsible-ai-toolbox](https://github.com/microsoft/responsible-ai-toolbox) | 主线 | 负责任 AI 的工具与实践 | 公平性、可解释性、错误分析、决策流程 |
| [Trusted-AI/AIF360](https://github.com/Trusted-AI/AIF360) | 专题 | 公平性指标与缓解算法 | 群体差异、偏差测量与治理 |
| [NVIDIA/NeMo-Guardrails](https://github.com/NVIDIA/NeMo-Guardrails) | 专题 | 对话式 AI 护栏框架 | 输入/输出/检索/执行护栏 |

## AI 产品管理专项库

| 仓库 | 结论 |
|---|---|
| [aza-ali/awesome-ai-product-management](https://github.com/aza-ali/awesome-ai-product-management) | 可作为新兴资源索引；目前体量较小，不足以单独承担完整学习路线 |
| [mayankbaluni/PM-ResourceLibrary](https://github.com/mayankbaluni/PM-ResourceLibrary) | 产品资源集合，可补书单和工具；AI 产品方法仍需另行融合 |

## 如何判断一个 GitHub 学习库是否值得投入

不要只看 Star。至少检查：

1. **作者与来源**：官方团队、标准组织、研究机构或有实践记录的维护者更优。
2. **更新时间**：AI 工具层内容超过 6—12 个月可能明显过时；基本原理可以更稳定。
3. **教学结构**：是否有清晰前置知识、学习目标、示例、练习和答案。
4. **可运行性**：示例是否能复现，依赖是否锁定，Issue 是否反映大面积失效。
5. **生产视角**：是否包含评测、监控、成本、安全和失败处理，而不只是 Demo。
6. **许可证**：没有 LICENSE 不代表可以复制、改编或商业使用。
7. **利益冲突**：工具厂商的材料通常对自家方案更友好，应交叉验证。

## 建议使用方式

- 先按本仓库 12 周路线搭骨架，再进入原仓库深挖。
- 每学一个主题，必须产出一个产品文档、实验或可演示原型。
- 所有外部模板都应改写为自己的业务场景，不要机械搬运。
- 每季度复核工具与仓库；产品原则、风险框架和评测思维可长期保留。

零基础不要直接从大型框架源码开始。课程已经把关键资源转成[任务化开源实验](../labs/open-source-labs.md)：指定阅读范围、运行目标、提交物和通过标准。

---

⬅️ [课程首页](../README.md) · 📚 [推荐书与一手资料](books-and-primary-sources.md) · 🧪 [任务化开源实验](../labs/open-source-labs.md)
