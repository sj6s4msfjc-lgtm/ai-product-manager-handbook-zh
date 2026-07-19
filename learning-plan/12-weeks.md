# 12 周项目制学习计划

每周 8—12 小时。默认完成[企业知识库客服助手](../projects/customer-support-assistant/README.md)，并用对比案例检验迁移。每周都提交原始证据、分析过程、产出和复盘。

开始前先阅读[产品完整生命周期](../start-here/product-lifecycle.md)和[产品类型分支](../start-here/product-type-branches.md)。12 周不是另一套目录，而是把完整生命周期压缩成可执行节奏；每周都标出自己位于发现、验证、交付还是运营循环。

## 第 0 周：准备与第一次成功运行

学习：[零基础准备](../start-here/00-before-you-start.md)、[术语表](../start-here/glossary.md)。

动手：完成[30分钟第一次体验](../start-here/01-first-30-minutes.md)，运行搜索基线和测试。

产出：环境记录、四次查询、至少两个失败解释。

验收：能说明“非AI基线”的作用；没有API也能完成。

## 第 1 周：从原始行为发现问题

学习：[业务环境与利益相关方](../docs/12-business-context-and-stakeholders.md)、[产品基本功的问题发现](../docs/01-product-fundamentals.md)。

动手：标注四段访谈中的事实、原话和推断，画问题树。

产出：10条事实、3个模式、2个根因、1个问题陈述、3个非AI方案。

验收：问题陈述不含“机器人、RAG、Agent”等方案词；数字有来源或明确标假设。

## 第 2 周：用户、JTBD、市场与策略

学习：[市场、竞争、定位与商业模式](../docs/13-market-strategy-and-business-model.md)，并复习细分、JTBD、TAM/SAM/SOM、机会比较和策略。

动手：选择首个细分，写功能/情绪/社会任务，建立带公式和假设的市场模型。

产出：细分表、JTBD、市场模型、机会对比、一页策略和非目标。

验收：能解释为什么暂不服务其他细分；市场数字可重算。

## 第 3 周：先体验，再选择技术

学习：[AI/ML/LLM基础](../docs/02-ai-ml-llm-foundations.md)。完成[开源Lab 0/1](../labs/open-source-labs.md)中的适合路线部分。

动手：比较规则、搜索、传统ML、纯LLM、RAG、Agent；从第一天开始记录安全失败。

产出：方案树、20个失败样本、模型/Prompt/输入版本记录。

验收：每个组件都有明确责任；不是因为“先进”而选Agent。

## 第 4 周：机会与最危险假设

学习：[机会发现](../docs/03-opportunity-discovery.md)。

动手：填写机会画布，分别验证价值、模型、系统、运营、商业和治理。

产出：人工/搜索基线、关键假设、最小实验、停止条件、Go/Experiment/No-go。

验收：实验只改变少量变量；失败时能结束或转向。

## 第 5 周：AI PRD 与失败体验

学习：[产品设计与交付](../docs/14-product-design-and-delivery.md)、[方案设计](../docs/04-solution-design.md)和[AI体验](../docs/06-ai-ux.md)。

动手：完成成功、澄清、拒答、降级、人工接管；写AI PRD。

产出：流程、数据/权限边界、自动化等级、非目标和验收标准。

验收：高风险动作不由Prompt单独控制；系统故障时仍有可用路径。

## 第 6 周：最小 Eval，不等产品做完

学习：[产品分析与实验](../docs/15-product-analytics-and-experimentation.md)和[数据与评测](../docs/05-data-and-evaluation.md)。

动手：人工评项目12条Eval，扩充到至少30条，包含普通、同义、边界、对抗、高风险和拒答。

产出：评分量表（Rubric）、错误分类、搜索基线成绩和高风险阻断项。

验收：能区分检索失败、生成失败和行为失败；不只报平均分。

## 第 7 周：原型和方案对比

无代码路线：人工模拟有引用问答。轻代码/进阶路线：按开源Lab运行一个生成或RAG示例。

动手：比较搜索、Prompt v1、Prompt v2；记录延迟和成本。

产出：结果表、三个严重失败、一次改进、回归结果。

验收：展示失败前后，不针对单个测试题写特例。

## 第 8 周：安全、隐私与红队

学习：[安全治理](../docs/08-safety-governance.md)与[开源Lab 6](../labs/open-source-labs.md)。

动手：测试提示注入、敏感信息、越权、虚假执行和资源耗尽。

产出：风险登记、威胁模型、权限矩阵、至少5条新增回归样本。

验收：每个高风险项都有预防、检测、响应、残余风险和Owner。

## 第 9 周：用户测试、采用与指标

学习：[GTM、增长与客户成功](../docs/16-gtm-growth-and-customer-success.md)和[指标与商业](../docs/09-metrics-and-business.md)。

动手：让5位用户完成任务，记录过程、引用使用、修正、人工接管和最终成功。

产出：指标树、观察记录、原型前后对比、目标用户从知道产品到首次价值的采用路径。

验收：不把满意度和生成次数当作任务成功。

## 第 10 周：交付、监控、GTM 和成本

学习：[LLMOps](../docs/07-delivery-and-llmops.md)。

动手：设计功能开关（Feature Flag）、灰度、链路追踪（Trace）、服务等级目标（SLO）、费用限制、降级和事故响应。

产出：上线清单、监控看板草图、GTM/培训/支持计划、三档成本敏感性分析。

验收：模型或供应商不可用时产品不会完全失控。

## 第 11 周：复杂系统的克制

学习：[传统 AI 与决策产品](../docs/17-traditional-ai-and-decision-products.md)、[进阶系统](../docs/10-advanced-systems.md)和[平台、组合与领导力](../docs/18-platform-portfolio-and-leadership.md)，对比发票识别和会议 Agent。

动手：提出一个高级RAG或Agent改进，再用Eval证明复杂性是否值得。

产出：当前架构与候选架构对比、收益/风险/成本、保留或放弃决定。

验收：允许结论是“不加入该组件”。

## 第 12 周：生命周期复盘、退场计划与答辩

学习：[高级结业项目](../docs/19-senior-capstone.md)和[作品集与工作表达](../docs/11-portfolio-and-interview.md)。

产出：8—12页案例，包含背景、证据、基线、决策、原型、Eval、风险、交付、采用、运营、结果、限制和下一步；另附继续/转型/退场决策与迁移计划；15分钟讲解。

最终验收：所有重要结论可追溯到证据；未上线数据明确标为原型；能回答成本翻倍、数据撤回、模型下线和高风险失败等反事实。

## 每周复盘模板

```text
本周最重要的证据：
原本相信但被推翻的假设：
最严重失败：
做出的决定及理由：
仍未知的问题：
下周最小实验：
```

---

⬅️ [全课程自测](../exercises/self-checks.md) · 🗺️ [课程首页](../README.md) · ➡️ [贯穿项目](../projects/customer-support-assistant/README.md)
