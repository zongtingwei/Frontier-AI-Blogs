---
article_id: 49b2d715a3af2e36f2e6
source_content_hash: 1575209c65953d30114549c5756aa96a5f95621f261b97a241ed2d463f1d3832
source_summary_hash: 2a56a0455aaab9c3ea722213f127e7a8f50f7def5159ae7a92b029db8d64821c
generated_at: '2026-11-13T10:49:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Long context support for Sonnet 4 is now in public beta
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:03+00:00'
  input_hash: e6f17efbfaed13ff56a3fc9efb486c15996c1cf20d124a0e170dd41129797310
---

# Claude Sonnet 4 now supports 1M tokens of context

The article reports that Claude Sonnet 4 was raising its context limit to 1 million tokens, five times the previous cap, targeting whole-repository code analysis, large-scale document synthesis, and multi-turn tool-calling agents. The capability launched in public beta, initially on the native platform for Tier 4 and custom rate-limit customers, plus the listed cloud platforms. Pricing for inputs above 200K tokens is higher for both input and output, and the article covers combining prompt caching and batch processing to reduce costs.

## Practical use

Helps plan data loading and budgeting for long-context tasks, especially identifying the billing change above 200K tokens and when caching or batching applies.

## Evidence and limitations

Context capacity does not guarantee accurate understanding of all content; production coding and multi-day agent results come mainly from customer quotes without systematic benchmarks. Availability, cloud platform status, and pricing were accurate only at the time.

[Source](https://claude.com/resources/articles/1m-context)
