# Anthropic's alignment training interventions

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

The blog describes Anthropic's interventions for aligning Claude across training stages: filtering pretraining data that could induce misaligned behavior; in SFT, using constitution-related synthetic documents, alignment demonstration transcripts, and filtered transcripts; and a two-stage RL setup where Phase 1 targets capabilities and Phase 2 targets behavior and alignment, supported by LLM graders, preference models, and behavioral rewards. Anthropic reports improvements on several alignment evaluations, while acknowledging the evaluation methods are imperfect.

## Practical use

Offers a complete view of frontier-model alignment training design, including data filtering categories, SFT data composition, RL environment quality monitoring, and reward design—useful as a reference architecture for alignment training.

## Evidence and limitations

Anthropic states this is a snapshot of current methods, not a normative guide, and interventions change across model generations; the metrics are imperfect and filtering reduces but does not eliminate misaligned behavior. Known flaws such as CoT leakage exist in training history, and effectiveness evidence comes from Anthropic's internal evaluations.

[Source](https://alignment.anthropic.com/training/interventions)
