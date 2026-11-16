# When AI Builds Itself: Anthropic's Evidence on Recursive Self-Improvement

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

An analysis from the Anthropic Institute reviewing internal and external evidence of AI accelerating AI development. Externally, METR finds the length of tasks models can complete independently doubling roughly every four months, with SWE-bench and CORE-Bench both saturated within two years. Internally, as of May 2026, over 80% of code merged into Anthropic's codebase was written by Claude, and per-engineer daily merged code in Q2 2026 was 8x the 2024 level; in fixed-goal model-training speedup tests, Claude rose from roughly 3x acceleration (Opus 4, May 2025) to roughly 52x (Mythos Preview, April 2026). The piece notes humans still dominate problem selection and research judgment, and outlines three scenarios, including full recursive self-improvement and slowdown or pause scenarios that would require globally verifiable coordination mechanisms.

## Practical use

Useful as a reference for Anthropic's self-reported AI-assisted R&D efficiency data, public benchmark trends, and its assessment of recursive self-improvement risk, relevant to discussions of AI R&D automation, governance, and pause-coordination mechanisms.

## Evidence and limitations

The 8x code figure is a line-count statistic the authors acknowledge may overstate true efficiency; the 4x productivity output is a subjective employee estimate and may be inflated. The training-speedup multiples depend on headroom in the starting code and do not reflect real training acceleration; automated research agent results have not fully transferred to production-scale models; and all data are Anthropic self-reported, with measurement and judge bias in evaluating research judgment.

[Source](https://www.anthropic.com/institute/recursive-self-improvement)
