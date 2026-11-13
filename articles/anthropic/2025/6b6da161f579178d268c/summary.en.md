---
article_id: 6b6da161f579178d268c
source_content_hash: caf3ded237ce75ad25aa50a5d42b6ac5bd4f1b6cf5df5e96de9c8601673405f3
source_summary_hash: 7618dd72217eb76d79d6f44674b95c1f3116f570ab0f0e9c85c6bee0459eaa76
generated_at: '2026-11-13T10:49:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude caches frequently used context between API calls, reducing costs
  and latency for long prompts.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:09+00:00'
  input_hash: 078e9eea85d24579584bd92770d349d0030c863fbcaadb0e979df99d7668b71c
---

# Prompt Caching with Claude

The article explains prompt caching, which reuses long documents, examples, codebase summaries, or conversation context across multiple API calls to cut repeated-input costs and first-token latency. Anthropic reported up to 90% cost savings and up to 85% latency reduction for long-prompt scenarios, with examples including book Q&A, many-shot prompting, and multi-turn conversations; at the time, cache writes cost 25% more than base input price and reads 10%. Updates on the page note the feature is generally available on the Anthropic API and in preview on two cloud platforms.

## Practical use

Helps judge whether applications with stable, repeated context should adopt caching, and how to estimate cost-benefit combining the write premium, read discount, and reuse frequency.

## Evidence and limitations

Maximum reductions and case figures do not apply to all requests; gains depend on context length and reuse patterns. The text retains early beta descriptions alongside updated status, and prices and model coverage are historical information.

[Source](https://claude.com/resources/articles/prompt-caching)
