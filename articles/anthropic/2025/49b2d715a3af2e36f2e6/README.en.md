# Claude Sonnet 4 now supports 1M tokens of context

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-12

The article reports that Claude Sonnet 4 was raising its context limit to 1 million tokens, five times the previous cap, targeting whole-repository code analysis, large-scale document synthesis, and multi-turn tool-calling agents. The capability launched in public beta, initially on the native platform for Tier 4 and custom rate-limit customers, plus the listed cloud platforms. Pricing for inputs above 200K tokens is higher for both input and output, and the article covers combining prompt caching and batch processing to reduce costs.

## Practical use

Helps plan data loading and budgeting for long-context tasks, especially identifying the billing change above 200K tokens and when caching or batching applies.

## Evidence and limitations

Context capacity does not guarantee accurate understanding of all content; production coding and multi-day agent results come mainly from customer quotes without systematic benchmarks. Availability, cloud platform status, and pricing were accurate only at the time.

[Source](https://claude.com/resources/articles/1m-context)
