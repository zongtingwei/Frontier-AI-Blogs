# Google 分析如何通过模型、硬件与能源选择降低 AI 训练碳排放

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-04-22

博客介绍 Google 对六个机器学习模型训练能耗和碳成本的分析，其中五个为自有模型。官方报告，Evolved Transformer 开发排放比一项广泛引用的估计低近100倍；GShard 与 Switch Transformer 采用稀疏激活，能耗不到同规模稠密模型预期值的十分之一且不牺牲准确率。文章提出结合模型、处理器、数据中心和能源选择，可将训练碳足迹降低至千分之一。

### 用途

为训练资源规划提供四个可分别评估的维度，并强调先降低耗电量、再考虑所在地电网及供能来源的碳强度。

### 证据与限制

这是 Google 对所选模型与基础设施的分析，千倍降幅取决于组合条件与比较基准，不能视为任意训练任务都能获得的实测收益。分析聚焦训练，不能据此推算所有 AI 使用或完整生命周期的排放。

[原文](https://blog.google/innovation-and-ai/technology/ai/minimizing-carbon-footprint)
