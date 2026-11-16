---
article_id: fe76df8ee90684ba13a0
source_content_hash: 63c5f061ce45be1b9169f18442543549058d1224455928144669412bc563e85a
generated_at: '2026-11-16T13:05:02+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 63c5f061ce45be1b9169
source_anchor: Google and NASA’s Jet Propulsion Laboratory (JPL) introduced MAPL-EMIT,
  an AI model that tracks methane emissions globally from space
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:05:02+00:00'
  source_content_hash: 63c5f061ce45be1b9169f18442543549058d1224455928144669412bc563e85a
  reading_scope: full_text
---

# MAPL-EMIT 从太空绘制全球甲烷排放

博客介绍 Google 与 NASA 喷气推进实验室在 PNAS 发表的 MAPL-EMIT 模型。该模型使用 NASA EMIT 仪器的卫星数据，并以 360 万个物理模拟甲烷羽流训练；官方称它比人工专家多检测 50% 的羽流，全球额外识别超过 23,000 个羽流，其中包括全球 25 个最大排放填埋场中的 24 个。Google 同时发布了 Earth Engine 全球羽流数据库、可视化应用、Kaggle 开源模型和 GitHub 推理工具。

**阅读价值：**可用于大范围甲烷源筛查、排放核查、气候政策制定和后续现场治理的目标选择。

**证据与限制：**检测结果依赖 EMIT 卫星观测、模拟训练数据和模型推理，博客没有说明所有地点的误报、漏报或排放量不确定性。识别羽流不等于完成排放治理或证明减排效果，实际应用仍需地面或其他观测验证。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-research/mapping-global-methane-emissions-from-space)
