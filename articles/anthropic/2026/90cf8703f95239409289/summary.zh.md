---
article_id: 90cf8703f95239409289
source_content_hash: 18f5adf8f0015598c8d1655e428e697c8ba56baa7cf3e9327c839b55ffbf37b9
generated_at: '2026-12-04T12:16:45+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 18f5adf8f0015598c8d1
source_anchor: Set maxEffortLevel at the top level of your settings or per model under
  modelSettings
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:45+00:00'
  source_content_hash: 18f5adf8f0015598c8d1655e428e697c8ba56baa7cf3e9327c839b55ffbf37b9
  reading_scope: full_text
---

# 管理员可限制 Claude Code 最高 effort 级别

博客介绍，当时管理员可通过限制 Claude Code 的 effort 级别，使支出更可预测。可在设置顶层配置 `maxEffortLevel`，也可在 `modelSettings` 下按模型设置；限制适用于所有 provider，包括 Amazon Bedrock、Google Cloud 和 Microsoft Foundry，用户仍可选择更低级别。

**阅读价值：**适合企业统一或分模型控制推理投入上限，同时保留用户降低 effort 级别的灵活性。

**证据与限制：**该设置只规定上限而非固定级别，博客未给出具体节省金额或不同级别对结果质量的影响。

[原文](https://claude.com/changelog/claude-code-max-effort-level)
