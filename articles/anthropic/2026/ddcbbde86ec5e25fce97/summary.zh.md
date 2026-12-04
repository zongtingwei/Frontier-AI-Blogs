---
article_id: ddcbbde86ec5e25fce97
source_content_hash: a7bc1bee966d562d0130d8db9d38c24309e0ca3106cd55e9d4c181590d929b22
generated_at: '2026-12-04T12:17:05+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: a7bc1bee966d562d0130
source_anchor: Any application still calling it needs a different model ID
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:05+00:00'
  source_content_hash: a7bc1bee966d562d0130d8db9d38c24309e0ca3106cd55e9d4c181590d929b22
  reading_scope: full_text
---

# Claude Opus 4.1 退役及模型迁移要求

博客介绍，Claude Opus 4.1 当时已退役，Claude API 对 claude-opus-4-1-20250805 的请求会返回错误。仍在调用该模型 ID 的应用必须更换模型，官方推荐迁移至 Claude Opus 5；研究人员可通过 External Researcher Access Program 申请持续访问。

**阅读价值：**帮助维护者识别失效的模型 ID、安排迁移，并为确有持续研究需求的用户提供申请渠道。

**证据与限制：**博客未说明退役原因、错误响应细节或其他替代模型，研究访问也需要申请而非自动保留。

[原文](https://claude.com/changelog/claude-opus-4-1-retired)
