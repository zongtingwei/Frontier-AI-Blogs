# Introducing Bloom: an open source tool for automated behavioral evaluations

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-19

The article explains how Bloom automatically generates many test scenarios around a single behavior, complementing Petri's focus on exploring unknown issues. Its four-stage pipeline converts a behavior description and seed configuration into interaction transcripts and aggregate metrics, supporting experiment management, transcript export, and static single-turn evaluation. Official validation shows it distinguishes nine of ten artificially induced behaviors from baselines and reproduces model rankings from self-preference evaluations; Sonnet 4's preferences dropped after extended thinking was added, mainly reflecting recognition of conflicts of interest and refusal to evaluate its own options.

## Practical use

Gives first-time users a pipeline overview to judge when to use open-ended auditing versus targeted measurement, and how to organize sample iteration and cross-model experiments.

## Evidence and limitations

Human-score comparisons covered only 40 transcripts, and users and tool responses in interactions are simulated by models. Configuration changes absolute metrics, so cited results need seed configurations. The page does not expand full limitations; the detailed report is only linked.

[Source](https://www.anthropic.com/research/bloom)
