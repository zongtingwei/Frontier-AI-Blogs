# The Assistant Axis: Situating and stabilizing the character of large language models

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-19

The blog describes building a "persona space" by extracting activation vectors for 275 character archetypes from three open-weight models (Gemma 2 27B, Qwen 3 32B, Llama 3.3 70B), finding that the principal component direction—the Assistant Axis—corresponds to assistant-like, professional human archetypes. The axis can monitor drift away from the assistant persona, and an "activation capping" intervention reduced harmful responses to persona-based jailbreaks without harming capabilities. Simulated dialogues also showed that therapeutic and philosophical conversations trigger natural persona drift.

## Practical use

Useful for understanding persona drift mechanisms and designing monitoring and interventions for persona-based jailbreaks and long-conversation drift; the research demo shows Assistant Axis activations viewable in real time on Neuronpedia.

## Evidence and limitations

Results are based on specific open-weight models and simulated dialogues (including self-harm scenarios), and intervention effects are researcher-reported. The link between natural drift and harmful behavior holds "sometimes but not always," making this early-stage mechanistic research with limited reference value.

[Source](https://www.anthropic.com/research/assistant-axis)
