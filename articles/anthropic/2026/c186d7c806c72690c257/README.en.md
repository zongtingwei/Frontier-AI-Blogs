# Increase web search accuracy and efficiency with dynamic filtering

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-17

The article describes dynamic filtering for web search and fetch tools, where Claude writes and executes code to filter search results before they enter the context, reducing irrelevant information. In Anthropic's tests on Sonnet 4.6 and Opus 4.6 with only search-related tools enabled, the two benchmarks improved by an average of 11% with 24% fewer input tokens. However, price-weighted token costs fell on Sonnet but rose on Opus, so the article recommends evaluating actual costs with representative queries.

## Practical use

It offers an implementation pattern for building multi-step retrieval and fact-verification agents, and clearly distinguishes input token savings from actual cost reductions, helping design evaluations that mirror production queries.

## Evidence and limitations

Results come from two models and two specific benchmarks, so similar gains are not guaranteed for all queries. The filtering code itself adds overhead, and Quora's effectiveness claims are customer-reported internal evaluations.

[Source](https://claude.com/resources/articles/improved-web-search-with-dynamic-filtering)
