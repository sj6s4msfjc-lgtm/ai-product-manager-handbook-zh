# 真实开源实验：读什么、做什么、交什么

更新时间：2026-07-18。外部项目会变化；运行前查看其 README、LICENSE 和最新提交。不要一次克隆全部仓库。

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
- 注意：官方仓库说明 GitHub Models 将于 2026年7月底停止，按其当前建议选择可用提供方或本地模型。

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
