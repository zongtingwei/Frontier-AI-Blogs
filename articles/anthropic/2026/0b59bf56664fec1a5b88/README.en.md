# Reducing cost and improving performance with Claude Platform

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-08

The article presents three cost-optimization approaches: increasing prompt cache hit rates, cleaning up stale or redundant instructions after model upgrades, and calibrating reasoning effort per task. It explains how stable prefixes, cache TTLs, and tool definitions affect costs, and describes claude-api skill commands available at the time for prompt auditing, configuration search, and combined cost optimization. Official results on four public benchmarks report roughly 24% to 73% cost reductions, with accuracy or pass rates on some tasks essentially unchanged.

## Practical use

Can be used to design an API cost-troubleshooting workflow: first locate cache and token overheads, then use task evaluations to compare prompts, models, and effort settings, keeping an independent test set to verify results.

## Evidence and limitations

Results come from vendor-specified benchmarks, model versions, and configurations and cannot be directly extrapolated to other applications. Some gains depend on batching, pricing at the time, and cache conditions, and the evaluations include later updates.

[Source](https://claude.com/resources/articles/reducing-cost-and-improving-performance-with-claude-platform)
