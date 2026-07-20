# 真实开源实验：读什么、做什么、交什么

更新时间：2026-07-20。外部项目会变化；运行前查看其 README、LICENSE 和最新提交。不要一次克隆全部仓库。

## Lab 0：生成式 AI 与环境准备

来源：[Microsoft Generative AI for Beginners 简体中文](https://github.com/microsoft/generative-ai-for-beginners/blob/main/translations/zh-CN/README.md)

- 阅读：课程设置、生成式 AI/LLM 入门、负责任 AI。
- 可跳过：与当前项目无关的特定模型营销内容。
- 提交：用自己的话解释 LLM、幻觉、RAG；写出客服助手的三个风险。
- 通过标准：解释中不出现“模型会搜索互联网”“RAG可以消灭幻觉”等错误。

## Lab 1：第一个生成应用

来源：[Microsoft 生成式 AI 课程的文本生成、聊天和搜索课程](https://github.com/microsoft/generative-ai-for-beginners)

- 阅读/运行：课程 06 文本生成、07 聊天、08 向量搜索；使用仓库当前 setup 说明。
- 提交：一次成功输出、一次失败输出、模型/Prompt/输入版本。
- 产品问题：它比本地搜索基线改善了什么，又新增了什么风险？
- 注意：模型目录、额度和接入方法会变化；以官方仓库当前的课程设置说明为准，并准备可替换的提供方或本地模型。

## Lab 2：AI 体验

来源：[Microsoft 课程 12：AI 应用 UX](https://github.com/microsoft/generative-ai-for-beginners/tree/main/12-designing-ux-for-ai-applications)

- 阅读：AI 体验原则。
- 修改：为客服助手画出成功、澄清、拒答、人工接管四条流程。
- 提交：流程图和一次5人任务测试记录。

## Lab 3：Prompt 与 Eval

来源：[Promptfoo](https://github.com/promptfoo/promptfoo)

- 先阅读 Quick Start，确认当前 Node.js 版本要求。
- 在独立实验目录运行官方 `getting-started` 示例，不直接把真实公司数据放入配置。
- 将项目 `data/eval.csv` 中5条低风险样本转成测试；比较 `prompts/v1.md` 与 `v2.md`。
- 提交：配置、结果截图/导出、三个错误样本和修复理由。
- 通过标准：不是只比较平均分；单独检查高风险行为。

## Lab 4：评测飞轮

来源：[OpenAI Cookbook：evaluation flywheel](https://github.com/openai/openai-cookbook/blob/main/examples/evaluation/Building_resilient_prompts_using_an_evaluation_flywheel.md)

- 阅读：分析、测量、改进三个阶段。
- 提交：从项目失败记录中建立一个错误分类，增加至少5条回归样本。
- 产品问题：你修复的是失败根因，还是只为测试样本写特例？

## Lab 5：RAG 评测

来源：[Ragas 当前规范仓库](https://github.com/vibrantlabsai/ragas)

- 阅读：RAG 评测的核心概念，不要求零基础直接读源码。
- 提交：区分检索失败与生成失败；人工标注10条 Groundedness。
- 进阶：按官方当前示例运行实验，并记录依赖版本和费用。

## Lab 6：安全与红队

来源：[OWASP GenAI Security Project](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) 与 [Promptfoo Red Team](https://github.com/promptfoo/promptfoo)

- 选择提示注入、敏感信息泄漏、过度授权三个风险。
- 为每个风险写正常、边界、恶意样本。
- 提交：威胁、攻击路径、系统控制、残余风险和负责人。
- 通过标准：不能把“在 Prompt 中要求模型不要泄漏”作为唯一控制。

## Lab 7：开源应用拆解

来源：[Awesome LLM Apps](https://github.com/Shubhamsaboo/awesome-llm-apps)

- 只选择一个低风险 Starter App，先检查 README、依赖、数据流和许可证。
- 运行前识别密钥、外部 API、数据发送目的地和成本。
- 提交：用户任务、架构、质量定义、三种失败、是否值得 Agent 化。
- 不建议把医疗、投资、招聘决策案例作为零基础默认项目。

## Lab 8：传统机器学习——从分数到阈值

来源：[scikit-learn 官方示例库](https://github.com/scikit-learn/scikit-learn/tree/main/examples)

- 阅读分类指标、概率校准、类别不平衡与阈值选择相关官方示例，不要求先读算法源码。
- 选择一个二分类示例，保留独立测试集，比较两个阈值的 Precision、Recall 和混淆矩阵。
- 提交数据/标签定义、泄漏检查、误报/漏报成本、推荐阈值和人工复核容量。
- 产品问题：离线指标提升后，采取什么干预，怎样证明业务增量？

## Lab 9：SQL 与产品分析——口径比语法更重要

来源：[DuckDB 官方仓库](https://github.com/duckdb/duckdb)与[官方示例](https://github.com/duckdb/duckdb-examples)

- 把虚构事件 CSV 导入本地 DuckDB，计算漏斗和首次价值后的次自然周留存。
- 提交表结构、SQL、时区/去重/测试账户规则、结果表和一个口径反例。
- 通过标准：不能把“首次价值后 7 天内动作”叫作次周留存；必须写分母和队列起点。

## Lab 10：开源实验平台拆解

来源：[GrowthBook 官方仓库](https://github.com/growthbook/growthbook)

- 阅读仓库的实验、指标和 Feature Flag 概念；先用示例数据，不连接真实生产系统。
- 写出随机单位、主指标、护栏、曝光事件、串组和停止条件在产品里如何表达。
- 提交一个“引用默认展开”实验配置草案，以及平台无法替你决定的五个业务判断。
- 注意：会配置平台不等于会做因果推断；样本量、网络干扰和新奇效应仍需单独判断。

## Lab 11：平台与开源生态

来源：[Backstage 官方仓库](https://github.com/backstage/backstage)

- 阅读 README、插件系统、贡献指南、版本/发布与安全说明。
- 拆解使用者、贡献者、维护者和企业采用者的不同任务，以及核心与插件的边界。
- 提交一页平台策略、首次成功旅程、插件治理、Build/Buy/TCO 和废弃计划。
- 通过标准：不能用 Star 数代替采用和开发者成功，也不能遗漏维护者负荷与供应链安全。

## 开源实验记录模板

```text
仓库、提交/版本：
运行环境：
执行命令：
输入数据与授权：
预期结果：
实际结果：
失败样本：
产品结论：
成本与风险：
下一步：
```
