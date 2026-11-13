# Prompt Caching with Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-14

The article explains prompt caching, which reuses long documents, examples, codebase summaries, or conversation context across multiple API calls to cut repeated-input costs and first-token latency. Anthropic reported up to 90% cost savings and up to 85% latency reduction for long-prompt scenarios, with examples including book Q&A, many-shot prompting, and multi-turn conversations; at the time, cache writes cost 25% more than base input price and reads 10%. Updates on the page note the feature is generally available on the Anthropic API and in preview on two cloud platforms.

## Practical use

Helps judge whether applications with stable, repeated context should adopt caching, and how to estimate cost-benefit combining the write premium, read discount, and reuse frequency.

## Evidence and limitations

Maximum reductions and case figures do not apply to all requests; gains depend on context length and reuse patterns. The text retains early beta descriptions alongside updated status, and prices and model coverage are historical information.

[Source](https://claude.com/resources/articles/prompt-caching)
