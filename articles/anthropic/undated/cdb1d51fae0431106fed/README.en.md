# Claude Haiku 5.5

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Anthropic released Claude Haiku 5.5, a fast, low-cost model for high-throughput, cost-sensitive tasks such as summarization, compression, database querying, and classification, as well as coding subagents, with the company stating it runs about 75% cheaper on average than Haiku 4.5. Reported benchmarks include GDPval-AA v2.1 at 1620 (vs. 735 for the predecessor), OSWorld 2.1 at 72.4%, and Terminal-Bench 4.0 at 39.2%, and it is the first Haiku-tier model with an adjustable effort setting. Anthropic also cut Sonnet 5.5 cache-read pricing by 50% (to $0.10 per million tokens) and offers monthly API credits to Max/Ultra/Team subscribers.

## Practical use

Helps developers weigh cost-versus-capability tradeoffs when replacing larger models with Haiku 5.5 for fast, high-volume workloads; migration guidance and the platform ID (claude-haiku-5-5) are usable directly, and new SDK computer use/browser use support enables lightweight agents.

## Evidence and limitations

Benchmark scores and customer latency/cost figures (e.g., HubSpot 92.8%, Ask in Document 0.84 vs 0.76) are vendor-reported or early-test results, not independently reproduced; the 90% price cut applies only to requests under 100,000 tokens; cyber safety allowed scope is broader than Sonnet 5.5 but penetration-testing tasks remain prohibited.

[Source](https://www.anthropic.com/claude-haiku-5-5)
