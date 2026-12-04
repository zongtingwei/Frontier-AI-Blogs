# 对话中增删工具并保留提示缓存

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-24

博客介绍，对话的工具列表无需再固定，可在相邻轮次之间添加或移除工具，同时保持提示缓存不变。这样，智能体可在任务需要时接入工具，并继续保留缓存带来的节省；请求需携带 mid-conversation-tool-changes-2026-07-01 头。

### 用途

适合按任务动态调整智能体工具集的开发者，在改变工具列表时避免失去已有提示缓存。

### 证据与限制

该能力当时在 Claude Fable 5、Claude Mythos 5、Claude Opus 5 和 Claude Opus 4.8 上测试，未说明其他模型支持情况，也未量化实际成本节省。

[原文](https://claude.com/changelog/mid-conversation-tool-changes-beta)
