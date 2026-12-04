# Claude Sonnet 5 Launch and Sonnet 4.6 Migration Notes

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-30

Anthropic reported substantial gains over Sonnet 4.6 in reasoning, tool use, coding, and knowledge work, with performance close to Opus 4.8 at a lower price. Introductory pricing through August 31 was $2 per million input tokens and $10 per million output tokens. Sonnet 5 was available on all plans and was the default for Free and Pro, while Max, Team, and Enterprise users could select it. Migration notes included a 1M-token context window, 128K maximum output tokens, and adaptive thinking enabled by default. Manual extended thinking with budget_tokens and non-default temperature, top_p, or top_k values returned 400 errors, and a new tokenizer produced about 30% more tokens for the same text.

## Practical use

The details support model selection, introductory API cost calculations, and migration planning for sampling parameters, thinking budgets, and token-volume estimates.

## Evidence and limitations

The performance and agentic-capability claims were official statements without benchmark details or independent verification in the blog. The quoted pricing was introductory and valid only through August 31, not a long-term price commitment.

[Source](https://claude.com/changelog/claude-sonnet-5)
