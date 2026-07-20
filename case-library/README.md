# 对比案例库：用不同产品检验迁移能力

贯穿项目负责完整闭环；对比案例负责改变输入、交付物、风险和商业模式。每个案例都按照“任务—证据—方案—指标—风险—生命周期差异—迁移练习”展开。

| 案例 | 产品形态 | 主要学习视角 | 与客服助手最不同的地方 |
|---|---|---|---|
| [AI 面试教练](ai-interview-coach.md) | AI 原生 B2C | 情绪需求、主观质量、隐私 | 没有唯一标准答案，信任与心理影响更强 |
| [用户流失预测](churn-prediction.md) | 传统 ML / B2B | 标签、阈值、因果干预 | 预测准确不等于干预有效 |
| [发票识别](invoice-extraction.md) | 多模态 / 企业流程 | 字段质量、人工复核、财务风险 | 结构化字段和错误后果比语言流畅度重要 |
| [会议行动助手](meeting-action-agent.md) | Agent / 工作流 | 工具权限、状态、幂等、审计 | 从生成文本升级为改变外部系统状态 |
| [内容 Copilot](content-copilot.md) | AI 功能型 / 创作 | 采纳、编辑、作者控制、版权 | 质量主观且用户希望保留创作控制 |
| [仓储智能巡检终端](hardware-smart-inspection-device.md) | 硬件 × AI | 供应链、端云、物理安全、售后与召回 | 软件版本之外还有设备批次、固件、维修和回收 |
| [校园闲置交易平台](two-sided-campus-marketplace.md) | 双边市场 | 流动性、冷启动、排序、信任与网络干扰 | 一侧优化可能伤害另一侧，个体实验会串组 |
| [线上问诊分诊辅助](regulated-medical-triage.md) | 强监管 | 预期用途、临床安全、质量体系、上市后监测 | 先定责任与风险，模型分数不能替代安全证据 |
| [开源 AI 评测平台](open-source-ai-eval-platform.md) | 开源生态 | 公共接口、治理、贡献、供应链和商业边界 | 使用者、贡献者、维护者与买家共同决定产品 |

> ✅ 后四个是“专项完整案例”：从问题、策略、设计、数据和发布一直写到运营与退场，可独立完成全生命周期练习。前五个是换场景对比案例，用于快速迁移单个知识点。

## 四类专项交叉审计矩阵

这张表不是目录，而是检查四种产品是否都走过同一条主线、又保留类型差异。点击每格进入案例对应章节。

| 审计方面 | 硬件 × AI | 双边市场 | 强监管 | 开源生态 |
|---|---|---|---|---|
| 问题与证据 | [现场跟岗与非 AI 替代](hardware-smart-inspection-device.md#0-业务环境与问题证据) | [买卖双方证据](two-sided-campus-marketplace.md#0-问题与市场边界) | [用途与近失事件](regulated-medical-triage.md#0-先定义用途与责任) | [脚本不可复现](open-source-ai-eval-platform.md#0-问题用户与治理起点) |
| 市场与经济 | [三年总拥有成本](hardware-smart-inspection-device.md#三年经济性不要只比较采购价) | [密度与单位经济](two-sided-campus-marketplace.md#平台单位经济抽成不是毛利) | [价值不以增量冒险](regulated-medical-triage.md#6-商业采用与伦理) | [维护者可持续性](open-source-ai-eval-platform.md#可持续经济模型与维护者容量) |
| 决策权 | [量产/召回签字](hardware-smart-inspection-device.md#决策权不是都在产品经理手里) | [多方平台决策](two-sided-campus-marketplace.md#多方决策权) | [临床/质量批准](regulated-medical-triage.md#谁能决定什么) | [社区治理](open-source-ai-eval-platform.md#治理与决策权) |
| 方案与需求 | [端云与硬件需求](hardware-smart-inspection-device.md#4-硬件产品需求文档与验收) | [状态机与信任](two-sided-campus-marketplace.md#3-双边服务蓝图) | [危害与追溯](regulated-medical-triage.md#需求追溯矩阵知道每个安全承诺怎样被证明) | [稳定接口与插件](open-source-ai-eval-platform.md#2-最小可行产品与公共接口) |
| 数据与评测 | [批次/环境分层](hardware-smart-inspection-device.md#5-数据评测与风险) | [网络干扰实验](two-sided-campus-marketplace.md#5-实验与因果) | [数字化安全评测](regulated-medical-triage.md#数字化安全评测示范) | [防评测刷榜](open-source-ai-eval-platform.md#5-质量安全与供应链) |
| 发布与门禁 | [EVT/DVT/PVT](hardware-smart-inspection-device.md#制造与召回门禁) | [单校成立再扩张](two-sided-campus-marketplace.md#8-运营扩张与退场) | [影子/灰度/停用](regulated-medical-triage.md#5-受控发布与质量体系) | [签名/物料清单/版本](open-source-ai-eval-platform.md#4-贡献与发布流程) |
| 运营与事故 | [维修、批次、降级](hardware-smart-inspection-device.md#7-上市策略运营与售后) | [争议、补贴、生态](two-sided-campus-marketplace.md#7-商业化与生态健康) | [监测与 CAPA](regulated-medical-triage.md#7-上市后监测与退场) | [供应链事件闭环](open-source-ai-eval-platform.md#一次供应链事件怎样闭环) |
| 迁移与退场 | [停产、备件、回收](hardware-smart-inspection-device.md#8-转型与退场) | [在途交易与身份数据](two-sided-campus-marketplace.md#8-运营扩张与退场) | [恢复人工与保存记录](regulated-medical-triage.md#7-上市后监测与退场) | [废弃接口与维护权](open-source-ai-eval-platform.md#8-迁移与退场) |

四篇均使用教学假设，不提供行业法规、医学、法律或财务结论。真正工作中要用所在地区与组织的证据重新设阈值并让有权角色批准。

## 怎样使用

学完一个方法后，不要问“客服助手怎么做”，而要选一个对比案例回答：哪些步骤保持不变；哪些指标、风险和协作方必须替换；是否仍然需要 AI；MVP 和退场条件有什么不同。

---

⬅️ [课程首页](../README.md) · 🗺️ [产品类型分支](../start-here/product-type-branches.md) · ➡️ [AI 面试教练](ai-interview-coach.md)
