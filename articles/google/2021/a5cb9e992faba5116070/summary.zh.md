---
article_id: a5cb9e992faba5116070
source_content_hash: ed83d94c08c694353f04ea86a6b857b6c7b1901412847cfbf864abd0fd751a6c
generated_at: '2026-11-16T11:21:27+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: ed83d94c08c694353f04
source_anchor: Specially designed models, processors and data centers can dramatically
  reduce energy requirements
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:27+00:00'
  source_content_hash: ed83d94c08c694353f04ea86a6b857b6c7b1901412847cfbf864abd0fd751a6c
  reading_scope: full_text
---

# Google 分析如何通过模型、硬件与能源选择降低 AI 训练碳排放

博客介绍 Google 对六个机器学习模型训练能耗和碳成本的分析，其中五个为自有模型。官方报告，Evolved Transformer 开发排放比一项广泛引用的估计低近100倍；GShard 与 Switch Transformer 采用稀疏激活，能耗不到同规模稠密模型预期值的十分之一且不牺牲准确率。文章提出结合模型、处理器、数据中心和能源选择，可将训练碳足迹降低至千分之一。

**阅读价值：**为训练资源规划提供四个可分别评估的维度，并强调先降低耗电量、再考虑所在地电网及供能来源的碳强度。

**证据与限制：**这是 Google 对所选模型与基础设施的分析，千倍降幅取决于组合条件与比较基准，不能视为任意训练任务都能获得的实测收益。分析聚焦训练，不能据此推算所有 AI 使用或完整生命周期的排放。

[原文](https://blog.google/innovation-and-ai/technology/ai/minimizing-carbon-footprint)
