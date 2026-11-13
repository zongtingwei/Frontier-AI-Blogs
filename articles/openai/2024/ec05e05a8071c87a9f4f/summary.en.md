---
article_id: ec05e05a8071c87a9f4f
source_content_hash: c7b73215bcb1cfb7683e1954e1808e0d0b54c1dae412e0eb86db7e2e1858f6ea
source_summary_hash: 38b0a158e0640664aaf3b559aa7850f04e8397afe39a1d30fb3d30d230c9975f
generated_at: '2026-11-13T10:50:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The API caches the longest prefix of a prompt that has been previously
  computed
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:03+00:00'
  input_hash: c9b0fe747da365bebfd0ca3823486b1e59ff49445db36a3f551df95abadcc2a5
---

# Prompt Caching in the API

The article describes Prompt Caching, then automatically applied to supported models, which reuses recently processed inputs to give cached inputs a 50% discount and faster prompt processing. Caching matches the longest previously computed common prefix, starting at 1,024 tokens in 128-token increments; responses report hits via cached_tokens, caches are typically cleared after 5 to 10 minutes idle and removed at latest one hour after last use, and are not shared across organizations.

## Practical use

Helps developers understand the value of reusing common prefixes in code context and multi-turn conversations, and to analyze historical call costs using cache-hit metrics.

## Evidence and limitations

The discount applies only to hit input tokens and does not cover all request costs; hits are constrained by prefix matching and cache retention, and model coverage, pricing, and policies reflect the article's time.

[Source](https://openai.com/index/api-prompt-caching)
