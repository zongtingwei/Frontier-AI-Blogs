# Towards Monosemanticity: Decomposing Language Models With Dictionary Learning

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The study uses sparse autoencoders to decompose the MLP activations of a 512-neuron layer in a one-layer Transformer into more interpretable features, focusing on 4,096 features from one training run. Human and automatic evaluations found features more interpretable than individual neurons, and ablation and fixed-activation experiments show some features causally affect predictions and generation of content such as Arabic script and base64. The paper also documents feature splitting as dictionary size grows, similar features across differently seeded models, and finite-state-machine-like behavior linked through generated tokens.

## Practical use

Provides mechanistic interpretability researchers an experimental template spanning activation decomposition, feature interpretation, and causal intervention; training details and visualizations help reproduce sparse autoencoder configurations, dead-feature resampling, and feature validation methods.

## Evidence and limitations

Core experiments are limited to small one-layer models, and quantitative cross-model comparisons mainly use same-architecture, same-data models differing only in seed. Weakly activating features may remain polysemantic, case studies are cherry-picked, evaluation excludes dead and very low-density features, and recovered loss contribution is not a full explanation; scaling to frontier models remains unverified and costly.

[Source](https://transformer-circuits.pub/2023/monosemantic-features/index.html)
