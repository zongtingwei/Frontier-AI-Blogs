# Bloom: an open source tool for automated behavioral evaluations

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-19

The article introduces the open-source Bloom framework, which generates scenarios for researcher-specified behaviors across four stages—understanding, ideation, interactive rollout, and judging—and quantifies their frequency and severity, releasing a benchmark over 16 models and four behavior categories. In official experiments it distinguished nine of ten artificially induced behaviors from baselines, and on 40 human-annotated transcripts Opus 4.1's judge scores correlated with human scores at a Spearman coefficient of 0.86. The article analyzes how configuration affects results and requires seed configurations to be reported alongside metrics.

## Practical use

Useful as a reference for turning discovered sycophancy, bias, or sabotage behaviors into batch evaluations, and for checking conclusion stability via ablations over judge models, scenario diversity, and interaction length.

## Evidence and limitations

Elicitation rates depend on scenario distribution and evaluation configuration and do not represent real deployment rates; user and tool responses are simulated, and the tool is weak at verifying objective correctness such as code execution. Human calibration used only 40 transcripts, and prompts were optimized against some Claude models.

[Source](https://alignment.anthropic.com/2025/bloom-auto-evals)
