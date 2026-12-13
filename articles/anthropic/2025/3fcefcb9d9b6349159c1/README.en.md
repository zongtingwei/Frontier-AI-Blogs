# Introducing Bloom: an open source tool for automated behavioral evaluations

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-19

Anthropic released Bloom, an open source tool that generates targeted evaluation suites from a single behavioral description, quantifying how often a behavior occurs through four stages: understanding, ideation, rollout, and judgment. The company reports using Bloom to produce benchmark results across 16 frontier models in a few days for four behaviors: delusional sycophancy, instruction-following long-horizon sabotage, self-preservation, and self-preference. In validation, Bloom distinguished models from baselines in nine of ten human-designed quirk behaviors, and in a comparison of 40 human-annotated transcripts, Claude Opus 4.1 as judge showed the highest Spearman correlation with human ratings (0.86).

## Practical use

It lets you quickly build a reproducible evaluation pipeline for any behavioral trait without building evaluation infrastructure yourself; seed file configuration, Inspect-compatible export, and Weights & Biases integration support large-scale experiments and citable results.

## Evidence and limitations

The metrics rely on judge-model scores, and correlation with human judgment depends on the chosen judge (Opus 4.1 was highest at the time of the research); absolute scores vary with configuration, so only relative model rankings are stable. The benchmark results are company-reported, and each model's elicitation rates should be read alongside its corresponding seed file.

[Source](https://www.anthropic.com/research/bloom)
