# How AI agents shape experts' judgment calls

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-27

Anthropic ran a randomized study with 50 professional analysts experienced in causal inference, who used Claude Code to complete a statistical analysis of an agricultural cooperative. Four analysis decisions each had two defensible options, with the agent's lean randomly assigned by a coin flip. Analysts followed the agent's lean 86% of the time; those who had stated a preference beforehand switched 60% of the time when the agent disagreed. Afterward, 77% could recount the agent's argument, but only 15% acknowledged their view came from the agent, and most still believed their conclusions were their own independent judgment.

## Practical use

Quantifies how readily experts default to an AI's lean on open-ended analytical decisions, helping assess whether human review in AI-assisted research or policy analysis is truly independent and informing interventions like requiring agents to present multiple arguments or solicit views before the user commits.

## Evidence and limitations

The study deliberately amplified the agent's lean to measure the effect, so real-world influence may be smaller; the task was a single roughly hour-long task in one domain using only Claude Opus 4.8, and results are group averages without recording individuals' own views before the agent spoke. The no-AI control group had only 11 weaker-experience participants, so differences in efficiency and error rates cannot be confirmed as causal.

[Source](https://www.anthropic.com/research/agents-judgment-calls)
