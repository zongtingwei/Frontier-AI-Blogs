# Activation Oracles: Training and Evaluating LLMs as General-Purpose Activation Explainers

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-19

The research trains Activation Oracles that take a target model's neural activations as input and answer questions about them in natural language, building training data from QA, classification, and self-supervised context prediction. OpenAI (Anthropic) reports the method matches or exceeds prior best methods on three of four out-of-distribution audit tasks and can analyze activations of fine-tuned models not covered by its training. Data ablations show performance improves with more training data and diversity, supporting the approach as a complement to mechanistic interpretability.

## Practical use

Gives researchers an audit approach for querying activations in natural language to probe hidden knowledge and post-fine-tuning anomalies, and highlights expanding training data as a researchable improvement direction.

## Evidence and limitations

The method does not reveal encoding mechanisms or computational algorithms and cannot exhaustively surface activation information. Explanations may come from the explainer's own inference or even confabulation, inference costs are high, and the full secret-extraction evaluation did not cover all four models.

[Source](https://alignment.anthropic.com/2025/activation-oracles)
