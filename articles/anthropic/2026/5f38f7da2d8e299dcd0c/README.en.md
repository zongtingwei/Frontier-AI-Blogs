# Automating eval design and hillclimbing with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-28

The blog introduces two new commands in the claude-api skill: /claude-api build-eval samples inputs by interviewing the user, in the order of production transcripts, bug reports, handwritten cases, and synthesized codebase data, and selects between programmatic checks or LLM-as-judge scorers. /claude-api hillclimb randomly splits train/test sets and proposes one change per round; if train improves while test stays flat, it flags overfitting and rolls back. Two examples are given: an internal customer-support benchmark (44 tickets, 30 search and 14 retention) was optimized from Opus 4.8's 74.4% accuracy at 4.6 cents per ticket to a final held-out 90.5% vs 78.6% at roughly one-fifth the cost, and the claude-api skill's own eval improved from 66% to about 88%.

## Practical use

Provides actionable design principles for building AI application eval sets and avoiding overfitting during hillclimbing (task close to production, headroom for frontier models, low variance, human-judgeable difficulty), plus concrete command usage and anti-overfitting measures (dataset splits, not pasting failures, structurally isolating answers) that can guide one's own eval and tuning workflows.

## Evidence and limitations

The example figures come from Anthropic internal benchmarks and officially self-reported results, with no third-party reproduction; the optimization gains depend on the specific task and model versions (pricing and performance of Opus 4.8, Opus 5.5, and Sonnet 5 reflect data at the time). The post is itself a product/method introduction, so generalization needs to be verified independently.

[Source](https://claude.dev/blog/automating-eval-design-and-hillclimbing)
