---
article_id: f9027d80e820682e90d7
source_content_hash: 2f7952f1648fdf4f8683df0c9d590fbc0c6db2e7fad38ece4373c908ba53c091
source_summary_hash: 6abcc78d354a5d57c957c132bd8c1c2a9bf48916f51c216872fe975650561168
generated_at: '2026-12-19T06:34:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reducing response times and giving developers discounts of up to 90%
  on cached input tokens
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:02+00:00'
  input_hash: 01ac96c8239b4ae92aafb5d3106c0a5438aff48f7128cde4ae901549464441d1
---

# Better prompt caching for GPT-6

OpenAI describes an improved prompt caching system for the GPT-6 series: eligible shared prefixes reused within a 30-minute window receive a cache discount of up to 90% on cached input tokens, with a higher default hit rate. New tools include a Prompt Caching Dashboard showing hit rates and cached/uncached token breakdowns, and diagnostics that identify cache_miss causes such as tools_changed along with affected token counts. Optimization techniques include explicit cache breakpoints, adjusting reasoning effort via configuration_update without breaking the cache, using allowed_tools and append-only developer messages to keep context reusable, and warming the cache at application startup to reduce latency.

## Practical use

Developers can monitor cache hits, diagnose misses, and design stable tool definitions and append-only instruction updates, reducing response times for long-running agent tasks and lowering cached input costs.

## Evidence and limitations

The discount and hit-rate claims are based on OpenAI's official description of the GPT-6 series, with the discount capped at 'up to 90%'; actual results depend on an application's prefix reuse, and each optimization should be validated against official guidance.

[Source](https://openai.com/index/better-prompt-caching-for-gpt-6)
