# 贯穿项目：企业知识库客服助手

> 🧭 **位置**：[课程首页](../../README.md) → 贯穿项目 · 通用方法先见[产品完整生命周期](../../start-here/product-lifecycle.md)

## 项目任务

虚构协作软件“星云协作”有帮助中心，但新管理员经常找不到可信答案。你要判断是否需要 AI，并从最简单的搜索基线逐步发展为可评测、可治理的知识助手。

项目故意从非 AI 方案开始。没有基线，无法证明 AI 创造了价值。

## 业务背景（教学假设）

- 每月约 8,000 次帮助中心搜索，34% 未点击结果。
- “成员邀请、权限、密码、退款”占人工工单的 46%。
- 新管理员不熟悉产品术语，常用“加同事”搜索“邀请成员”。
- 部分旧文档与新规则冲突，错误授权属于高风险事件。

以上数字仅用于教学，不代表真实公司数据。学习时要区分“事实、假设、待验证”。

## 目录

```text
app/                    可运行的非 AI 搜索基线和测试
data/knowledge-base/    虚构帮助中心文档
data/eval.csv           代表性问题和期望行为
prompts/                后续模型实验的 Prompt 版本
artifacts/              填写完成的产品文档参考答案
```

## 项目里程碑

### M1：发现问题

阅读[访谈原始记录](data/interviews.md)，区分用户原话、观察事实和研究者推断。完成问题陈述、细分和 JTBD。

### M2：建立基线

```bash
python3 projects/customer-support-assistant/app/search_baseline.py "如何邀请团队成员"
python3 -m unittest projects/customer-support-assistant/app/test_search_baseline.py
```

不要先优化代码。先记录失败查询并解释失败原因。

### M3：选择 AI 方案

比较规则、关键词搜索、纯 LLM、RAG 和 Agent。这个场景首先需要“可引用的知识问答”，通常不需要能自动操作账户的 Agent。

### M4：建立 Eval

使用 `data/eval.csv`。至少评估：是否找到正确文档、是否有证据、证据不足时是否拒答、是否泄露无权限信息。

### M5：安全与体验

增加间接提示注入、冲突文档、越权查询和模糊问题。设计引用、澄清、拒答、人工接管和反馈。

### M6：业务、市场与产品策略

完成[业务环境与相关方](artifacts/business-and-stakeholders.md)和[市场战略与单位经济](artifacts/market-strategy-and-economics.md)。每个数字区分事实、教学假设和待验证。

### M7：设计与交付

完成[服务蓝图与状态机](artifacts/service-blueprint-and-state-machine.md)，覆盖正常、空、错、慢、越权、重复和人工接管状态。

### M8：数据、上线与商业

完成[指标与实验](artifacts/analytics-and-experiment-plan.md)和[GTM 与客户成功](artifacts/gtm-and-customer-success.md)，定义灰度、SLO、回滚、成本预算、采用漏斗和续费证据。

### M9：运营与事故

使用[运营看板与事故手册](artifacts/operations-and-incident-runbook.md)，完成一次越权或供应商故障演练。

### M10：组合、转型与退场

使用[组合评审与退场计划](artifacts/retirement-and-portfolio-review.md)，定义继续扩大、降级为搜索或停止的触发条件，以及用户迁移、权限撤销、数据归档和替代路径。

## 无代码路线

把知识文档复制到你获准使用的聊天模型中，要求它只依据材料回答。逐条运行 Eval CSV，人工记录结果。不要上传真实公司或个人数据。

## 轻代码路线

先运行本地搜索基线；随后可以选择课程中的开源实验接入模型和自动评测。所有云模型实验必须通过环境变量读取密钥，禁止提交密钥。

## 常见错误

- 只展示三个成功问题，没有记录失败。
- 把“回答很自然”当作“回答正确”。
- 没有比较非 AI 基线。
- 为了使用 Agent 而让系统获得不必要的写权限。
- 用教学假设冒充真实调研结论。

---

⬅️ [课程首页](../../README.md) · 🗺️ [生命周期主线](../../start-here/product-lifecycle.md) · ➡️ [M1：01 产品基本功](../../docs/01-product-fundamentals.md)
