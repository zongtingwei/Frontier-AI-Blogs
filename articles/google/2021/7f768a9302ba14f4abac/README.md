# Pathways：结合多任务、多模态与稀疏激活的下一代 AI 架构

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-10-28

博客介绍 Google 当时正在构建的 Pathways 架构，目标是让单一模型复用并组合已有技能，处理大量任务，同时理解视觉、声音、语言及更抽象的数据。其设计强调按任务动态调用相关网络部分，以扩大能力并降低计算能耗；官方以 GShard 和 Switch Transformer 为例，称两者保持稠密模型准确性的同时，能耗低于同等规模稠密模型预期值的十分之一。

### 用途

可用于梳理通用模型的三条设计方向：跨任务知识迁移、多模态概念共享，以及通过稀疏路由控制计算成本。

### 证据与限制

Pathways 的综合能力主要是架构愿景，文中没有提供其完整系统的评测。能耗数字来自两个已有模型的官方表述，不能直接视为 Pathways 的实测结果。

[原文](https://blog.google/innovation-and-ai/products/introducing-pathways-next-generation-ai-architecture)
