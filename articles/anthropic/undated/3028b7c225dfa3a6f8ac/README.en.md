# Circuits Updates — May 2023

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This update focuses on superposition: using dictionary learning to extract features from model activations and exploring feature counts via sparse coding and total dictionary information; in synthetic experiments, solutions matching the true number of factors lie on the rate–distortion tradeoff frontier. It also discusses biases in dictionary learning and pseudo-feature risks, shows cross-attention-head circuit superposition and feature manifold discretization in toy models, and compiles related mechanistic interpretability research.

## Practical use

Helps readers understand definitional, dictionary-size, and decoding-assumption issues in sparse feature extraction, and reminds researchers to avoid interpreting individual attention heads in isolation.

## Evidence and limitations

These are informal research notes, with core experiments mostly on synthetic data or toy models; the authors have not confirmed that sparse decomposition reveals the fundamental features of real models, and some geometric and discretization phenomena may stem from optimization problems.

[Source](https://transformer-circuits.pub/2023/may-update/index.html)
