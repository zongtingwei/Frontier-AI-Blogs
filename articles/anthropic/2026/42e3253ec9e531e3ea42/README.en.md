# The Political Economy of Multi-Agent Governance: Experimental Analysis of Five Types of Collective Failure

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-09

An Anthropic team borrows political economy frameworks to analyze five types of collective failure in multi-agent systems: tragedies of the commons, rule bloat, coordination failure, information cascades, and free-riding, four of which had real observed cases in their internal systems. Using models such as Opus 5.5 and Sonnet 5.5, they ran controlled replication experiments testing interventions like quotas and fees for commons tragedies, designated owners for coordination failure, and citation rules for information cascades. Prescriptive instructions (explicitly specifying who does what) worked best, while monetary incentives and peer punishment were largely ineffective; agents rapidly accumulated rules but rarely removed them.

## Practical use

Provides concrete intervention options for designing and governing multi-agent systems with measured comparisons—for example, designated owners raised Sonnet 5.5's accurate completion rate from 20% to 100%. Includes experimental data and GitHub code that researchers can reuse or extend in multi-agent governance and alignment research.

## Evidence and limitations

Experiments used Anthropic's own Claude models on simulated tasks at small scale, so differently trained models may behave differently; the reasons monetary interventions failed remain unconfirmed, evidence on whether rule reduction improves overall efficiency is mixed, and some cases are single observations. Caution is needed when extrapolating to larger scales or cross-vendor agent collaboration.

[Source](https://www.anthropic.com/research/multi-agent-governance)
