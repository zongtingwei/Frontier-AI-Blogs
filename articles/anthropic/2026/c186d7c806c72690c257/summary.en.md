---
article_id: c186d7c806c72690c257
source_content_hash: e907129b0ffdac0da675bf7f20fac9589f1355ee9a23c20abdf0f9c76aec2e2e
source_summary_hash: 4ec7e2ac6fd68ad5c593742cb7dee77bb4a6e57aace2feddd2a2ad7628baf6fa
generated_at: '2026-11-13T10:56:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Token costs will vary depending on how much code the model needs to
  write to filter context.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:18+00:00'
  input_hash: 1d0a3016e8b79a40c4e02f5052215569681f658e90ffe213911f6641a47477a7
---

# Increase web search accuracy and efficiency with dynamic filtering

The article describes dynamic filtering for web search and fetch tools, where Claude writes and executes code to filter search results before they enter the context, reducing irrelevant information. In Anthropic's tests on Sonnet 4.6 and Opus 4.6 with only search-related tools enabled, the two benchmarks improved by an average of 11% with 24% fewer input tokens. However, price-weighted token costs fell on Sonnet but rose on Opus, so the article recommends evaluating actual costs with representative queries.

## Practical use

It offers an implementation pattern for building multi-step retrieval and fact-verification agents, and clearly distinguishes input token savings from actual cost reductions, helping design evaluations that mirror production queries.

## Evidence and limitations

Results come from two models and two specific benchmarks, so similar gains are not guaranteed for all queries. The filtering code itself adds overhead, and Quora's effectiveness claims are customer-reported internal evaluations.

[Source](https://claude.com/resources/articles/improved-web-search-with-dynamic-filtering)
