# 30 分钟第一次体验：运行搜索基线

> 🧭 **位置**：[课程首页](../README.md) → 第一次体验 → [00 角色与地图](../docs/00-role-and-roadmap.md)

目标不是学会编程，而是建立第一个关键认知：在接入 AI 前，先测量简单方案能做到什么。

## 轻代码路线

在仓库根目录运行：

```bash
python3 projects/customer-support-assistant/app/search_baseline.py "如何邀请团队成员"
```

你应该看到若干搜索结果，每条包括文件名、分数和文本片段。再试：

```bash
python3 projects/customer-support-assistant/app/search_baseline.py "怎么加同事"
python3 projects/customer-support-assistant/app/search_baseline.py "忘记密码怎么办"
python3 projects/customer-support-assistant/app/search_baseline.py "退款多久到账"
```

记录：哪些表达能找到正确答案，哪些找不到，为什么？这就是第一批失败样本。

运行内置测试：

```bash
python3 -m unittest projects/customer-support-assistant/app/test_search_baseline.py
```

## 无代码路线

打开 `projects/customer-support-assistant/data/knowledge-base/`，用编辑器自带搜索查找上面的四个问题。记录你搜索的关键词、找到的文档和耗时。

## 你刚刚完成了什么

- 建立了非 AI 基线
- 发现“用户语言”和“文档语言”可能不同
- 得到可比较的任务样本
- 开始用证据而不是 Demo 判断 AI 是否必要

下一步不是立刻接大模型，而是理解用户为什么找不到、问题有多大，以及什么结果才算改善。

---

⬅️ [产品完整生命周期](product-lifecycle.md) · 🗺️ [课程首页](../README.md) · ➡️ [00 角色与地图](../docs/00-role-and-roadmap.md)
