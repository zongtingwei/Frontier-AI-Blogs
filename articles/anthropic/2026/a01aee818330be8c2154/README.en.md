# Combining capability and safety metrics to pace frontier AI development

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-04

The blog publishes Anthropic’s pretraining loss curves, noting that loss predicts capabilities after pretraining but does not adequately capture reinforcement learning gains, is sensitive to training choices, and could push labs toward more reinforcement learning if used alone to set limits. Anthropic reports nearly identical pretraining losses for Claude 3.5, 3.6, and 3.7 Sonnet, despite respective scores of 130, 133, and 140 on its internal aggregate capability index, AECI. The authors recommend combining post-training capabilities, monitoring evasion capabilities, the extent of AI acceleration of research and development, and human involvement, alongside audits by independent evaluators.

## Practical use

The article offers guidance for designing model capability assessments and mechanisms to pace development: track capability changes from both pretraining and reinforcement learning, and include monitoring evasion tests, evaluator access to internal research and development models, and independent audits.

## Evidence and limitations

The two labs’ loss values use different datasets and units and cannot be directly compared; AECI also compares Claude’s best internal configurations with OpenAI’s public configurations, while aggregate benchmarks risk saturation and manipulation. The suggestion that more pretraining may be safer than more reinforcement learning rests only on preliminary, indirect evidence: the experiments were not strictly controlled, and evaluation awareness may affect results, so they do not establish causality.

[Source](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)
