# Circuits Updates – June 2026

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The research team introduces turn-averaged sparse autoencoders: averaging the residual stream across tokens in a single conversation turn before training an SAE, reducing activations to interpret and highlighting high-level behavioral features. Experiments on Qwen-2.5-7B-Instruct with LMSYS-Chat-1M, using Sonnet 4.6 as judge, found turn-averaged features achieve 74% discriminability versus 95% for per-token features, but a 77% preference in coverage ratings of complete turn descriptions.

## Practical use

Offers a research approach for reducing feature-reading burden in auditing long conversations, and highlights the trade-off between high-level semantic coverage and discriminability of specific text.

## Evidence and limitations

The authors explicitly frame the update as preliminary research communication; evaluation relies on model judges and a specific experimental setup, with detailed evidence on nested architectures and causal interventions deferred to another paper.

[Source](https://transformer-circuits.pub/2026/june-update/index.html)
