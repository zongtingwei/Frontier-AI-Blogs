---
article_id: c53461f874416374d13f
source_content_hash: 91ff13125ea8dbaab9927838b2d2a02960cb9c7b64a30dacb4916944caa511a0
source_summary_hash: 4170fedc9b1e5aa510a2c9e84b6384d3bf51d5ba1ba48a80dd65f6c3f8b3f962
generated_at: '2026-12-13T12:42:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: send batches of up to 10,000 queries per batch. Each batch is processed
  in less than 24 hours and costs 50% less
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:04+00:00'
  input_hash: bb940c124999bbc07872944d2dd6f0947b2975596612e2c0991cc946eaf0254f
---

# Introducing the Message Batches API

Anthropic's Message Batches API allows asynchronous submission of up to 10,000 queries per batch, processed within 24 hours, with a 50% discount on both input and output tokens. At launch, it was in public beta supporting Claude 3.5 Sonnet, Claude 3 Opus, and Claude 3 Haiku, with higher rate limits. The post includes a batch pricing table and cites Quora's use of the API for summarization and highlight extraction.

## Practical use

Helps developers evaluate cost and throughput for non-realtime workloads such as dataset analysis, document processing, and translation; the pricing table supports cost estimation.

## Evidence and limitations

Prices, supported models, and platform availability reflect December 2024 blog information; beta features may change, so users should check the latest official documentation.

[Source](https://claude.com/resources/articles/message-batches-api)
