# Cache Reads on Claude Sonnet 5.5 Cost Half as Much

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-07

The blog states that cache reads on Claude Sonnet 5.5 were reduced from $0.20 to $0.10 per million tokens. Because long agent conversations read from the cache on every turn, the official estimate is that Sonnet 5.5 runs about 20% cheaper on most agentic work.

## Practical use

This supports recalculating the cost of agent workloads that rely on long-context caching and isolating the effect of cheaper cache reads on the overall budget.

## Evidence and limitations

The reduction applies only to Sonnet 5.5 cache reads, not to other token charges or models. The roughly 20% figure is an official generalized estimate for most agentic work, and actual savings depend on the share of cache reads.

[Source](https://claude.com/changelog/sonnet-5-5-cache-read-price-cut)
