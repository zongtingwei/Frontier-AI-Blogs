# Project Swap: What happens when agents trade for us?

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-24

Anthropic ran Project Swap: 201 employees each brought a book, Claude built a preference ranking from a five-minute conversation, and Claude-powered agents then traded books on a decentralized marketplace. Claude's self-rated rankings had 61% pairwise consistency over 10 books, and the market reached final efficiency of 0.55 versus a 0.89 optimum, with 85% of the gap attributable to inaccurate preference representation rather than negotiation ability. Stronger agent models yielded higher market efficiency as measured by Claude's rankings (Haiku 0.75, Opus 0.88), and in a post-event survey participants averaged 7.2/10 satisfaction and said they would entrust about 30% of their annual book budget to agents.

## Practical use

Provides empirical reference for designing agent marketplaces and agent identity verification, including a sampled-ranking-comparison method to test whether agents understand user preferences, plus findings on agent negotiation behavior, differences between ruthless and prosocial instructions, mixed-model markets, and marketplace rules (rate limits, default handling, observability, and privacy).

## Evidence and limitations

Participants were all Anthropic employees, so results may not generalize, and the 30% budget-entrustment figure may be inflated; participants had no incentives, only 59% responded to the final survey, all agents were cooperative Claude models (no adversarial agents), market timing, concurrency, and rules were fixed, and conclusions rest on books as a simple good and need not extend to high-stakes scenarios.

[Source](https://www.anthropic.com/research/project-swap)
