---
article_id: 7f768a9302ba14f4abac
source_content_hash: d1cae76978b20a20a2b90cbeb57059504b7227fded349090f3bb4da382cadb61
generated_at: '2026-11-16T11:21:03+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d1cae76978b20a20a2b9
source_anchor: We can build a single model that is “sparsely” activated, which means
  only small pathways
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:02+00:00'
  source_content_hash: d1cae76978b20a20a2b90cbeb57059504b7227fded349090f3bb4da382cadb61
  reading_scope: full_text
---

# Pathways：结合多任务、多模态与稀疏激活的下一代 AI 架构

博客介绍 Google 当时正在构建的 Pathways 架构，目标是让单一模型复用并组合已有技能，处理大量任务，同时理解视觉、声音、语言及更抽象的数据。其设计强调按任务动态调用相关网络部分，以扩大能力并降低计算能耗；官方以 GShard 和 Switch Transformer 为例，称两者保持稠密模型准确性的同时，能耗低于同等规模稠密模型预期值的十分之一。

**阅读价值：**可用于梳理通用模型的三条设计方向：跨任务知识迁移、多模态概念共享，以及通过稀疏路由控制计算成本。

**证据与限制：**Pathways 的综合能力主要是架构愿景，文中没有提供其完整系统的评测。能耗数字来自两个已有模型的官方表述，不能直接视为 Pathways 的实测结果。

[原文](https://blog.google/innovation-and-ai/products/introducing-pathways-next-generation-ai-architecture)
