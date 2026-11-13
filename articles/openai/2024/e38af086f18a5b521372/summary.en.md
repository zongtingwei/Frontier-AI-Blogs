---
article_id: e38af086f18a5b521372
source_content_hash: df6d724c0b71375008046fd08aed0e22bc4614a39bea880df9f31f106a9cdab5
source_summary_hash: 413e7744249496ee24a2d9a03a4b9241872d2915b4ef77315839a9599e5ce9a9
generated_at: '2026-11-13T10:50:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: developers can now assign permissions to API keys from the
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:02+00:00'
  input_hash: 2981bd95ea832a61500750c2c01d9f36b697a52600146627f415a76f668e9235
---

# New Embedding Models and API Updates

The article introduces text-embedding-3-small and text-embedding-3-large, reporting improved multilingual retrieval and English task benchmarks over ada-002, plus support for shortened vectors to trade off performance, storage, and compute costs. OpenAI also announced GPT-3.5 Turbo price cuts and version updates, GPT-4 Turbo preview improvements, text moderation model updates, and new API key permission controls and per-key usage tracking.

## Practical use

Provides a reference for evaluating embedding dimensions and cost in retrieval systems, and shows how per-key usage tracking by team, product, or feature can be implemented.

## Evidence and limitations

Benchmark averages do not guarantee retrieval gains on specific corpora, and shortened vectors still need task-level validation; prices, alias targets, and release plans were announcements at the time and should not be treated as current configuration.

[Source](https://openai.com/index/new-embedding-models-and-api-updates)
