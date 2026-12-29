---
article_id: 6f8368ac763b73731923
source_content_hash: 319a4f97c720b07408ece5161bd5df042ff07b4b34dac9cf6fcc398341324e69
source_summary_hash: 2f25c7eb897637e66e3b52c7d0590f78d7584cad2f65384f741a7a8f5ee38787
generated_at: '2026-12-29T00:39:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT‑5.6 Sol scored 13.3% with the standard harness. After enabling
  retained reasoning and compaction
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-29T00:40:20+00:00'
  input_hash: 4365ecb0642e8c303ccab06c33df2c9cf290e546a6b4ed483f212165d2c01100
---

# The builder's guide to GPT-5.6

The blog presents the GPT-5.6 model family as delivering high agentic performance at lower cost: the smaller models Luna and Terra scored 84.04% on BrowseComp for $1.33, close to GPT-5.5 (Extra High)'s 84.36% at $33.27. The Responses API adds three capabilities: retained reasoning across calls with compaction for long conversations, native multi-agent orchestration, and programmatic tool calling (the model writes JavaScript to process tool outputs outside the context window). OpenAI reports that with retained reasoning and compaction enabled, GPT-5.6 Sol's ARC-AGI-3 score rose from 13.3% to 38.3% with roughly 6x fewer output tokens.

## Practical use

Offers developers concrete model-selection and architecture guidance for building agents: use smaller models like Terra/Luna with lower reasoning effort for high-throughput or latency-sensitive steps, and cut cost and latency via prompt caching (TTL of at least 30 minutes, cache breakpoints and prompt_cache_key), multi-agent parallelism, and programmatic tool calling.

## Evidence and limitations

The performance and cost figures are OpenAI's own benchmarks plus startups' self-reported production results, and reflect the models and API as of publication. The ARC-AGI-3 gain depends on a specific harness setup, so real-world benefits for other workloads need independent verification.

[Source](https://openai.com/index/builders-guide-to-gpt-5-6)
