# Prompt Caching in the API

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-10-01

The article describes Prompt Caching, then automatically applied to supported models, which reuses recently processed inputs to give cached inputs a 50% discount and faster prompt processing. Caching matches the longest previously computed common prefix, starting at 1,024 tokens in 128-token increments; responses report hits via cached_tokens, caches are typically cleared after 5 to 10 minutes idle and removed at latest one hour after last use, and are not shared across organizations.

## Practical use

Helps developers understand the value of reusing common prefixes in code context and multi-turn conversations, and to analyze historical call costs using cache-hit metrics.

## Evidence and limitations

The discount applies only to hit input tokens and does not cover all request costs; hits are constrained by prefix matching and cache retention, and model coverage, pricing, and policies reflect the article's time.

[Source](https://openai.com/index/api-prompt-caching)
