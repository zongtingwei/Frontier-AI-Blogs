# The assistant axis: situating and stabilizing the character of large language models

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-19

Researchers extracted activation representations of 275 personas across three open-weight model families (Gemma, Qwen, and Llama), finding the principal direction of persona space corresponds to how 'assistant-like' a model behaves, and ran intervention experiments on persona adoption. The report states that clamping anomalous activations along this direction reduces persona jailbreaks and harmful outputs in simulated long conversations while preserving measured capabilities; scenarios involving emotionally vulnerable expression and AI self-discussion are more prone to persona drift.

## Practical use

Provides measurable internal representations and intervention methods for studying persona stability, serving as a reference for long-conversation safety monitoring, jailbreak defense, and mechanistic interpretability.

## Evidence and limitations

Results are limited to three model families, tested tasks, and simulated conversations, and cannot guarantee universal safety or full capability preservation; cases involving delusion and self-harm are model behavior experiments, not clinical research or evidence of therapeutic effect.

[Source](https://www.anthropic.com/research/assistant-axis)
