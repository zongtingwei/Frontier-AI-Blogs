# Progress on Attention

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The article surveys interpretability work on attention: multi-token transcoders jointly learn what information moves and how, with experiments supporting attention superposition across heads, cross-layer representations, and conditional coupling of QK and OV. Restricting features to single heads worsens the sparsity-reconstruction tradeoff, and feature clustering showed no discrete OV dimension families; the team also explored QK diagonalization to explain how attention patterns form, but low-rank schemes still struggle to balance reconstruction quality and sparsity.

## Practical use

Provides a method comparison and research roadmap for attention circuit analysis, clarifying what MTC, attention-value SAEs, and output SAEs each reveal, and what questions current tools cannot yet answer.

## Evidence and limitations

This is a preliminary experimental update, with several results from an 18-layer model. MTC inherits the original model's attention patterns and cannot explain how they form; QK diagonalization difficulties could stem from architectural limits or training issues, with no conclusion yet.

[Source](https://transformer-circuits.pub/2025/attention-update/index.html)
