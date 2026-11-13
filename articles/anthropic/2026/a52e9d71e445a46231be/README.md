# Claude 如何加速蛋白质设计与分析化学

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-18

官方报告了两项实验：Claude 调度专用蛋白设计与折叠模型，在 15 个靶点中为 14 个设计出经外部实验室验证的结合蛋白，共从 1,320 个设计中获得 354 个结合蛋白，不同设置命中率为 22.6% 至 35.1%。另一实验中，Opus 5 分别用 23 和 19 分钟处理同一质控样品的 NMR 与 LC-MS 原始文件，氢计数及纯度结果与合同实验室分析接近。

### 用途

为研究者评估通用代理编排专用模型、筛选蛋白候选及处理仪器原始数据提供参考；文中公开提示词与实验数据，有助于复核流程。

### 证据与限制

结合结果属于湿实验验证，不代表药效或临床有效性；蛋白设计依赖大量 GPU 资源且仍需进一步表征。化学分析仅展示一个样品，报告交付时间也不能直接等同于人工分析耗时。

[原文](https://www.anthropic.com/research/Claude-accelerates-protein-design)
