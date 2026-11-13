# Quantifying infrastructure noise in agentic coding evals

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-05

Anthropic held models, task sets, and eval frameworks fixed while varying resource allocation, finding Terminal-Bench 2.0 success rates differed by 6 percentage points between strictly constrained and unrestricted setups. Up to roughly a tripling of resource headroom, changes mostly reduced infrastructure errors and stayed within noise; further relaxation enabled more resource-intensive solution strategies, with a smaller improvement also seen in SWE-bench experiments. The article recommends reporting both resource guarantees and hard caps separately, and calibrating the range between them with experiments.

## Practical use

Provides directly actionable methods for reproducing leaderboards, setting container resource limits, and comparing models, reminding evaluators to treat the runtime environment as an experimental variable.

## Evidence and limitations

The threefold-headroom figure is an empirical result from specific experiments and cannot serve as a fixed standard for all evals. Non-Claude models have not been rigorously validated, and effects of time of day and API latency are only observational descriptions.

[Source](https://www.anthropic.com/research/infrastructure-noise)
