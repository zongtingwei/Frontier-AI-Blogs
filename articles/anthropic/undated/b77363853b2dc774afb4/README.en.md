# Circuits Updates - April 2024

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This update collects preliminary interpretability research from Anthropic's team. Using a four-layer model's residual stream as a case study, they observe that sparse autoencoder (SAE) loss falls roughly as a power law with compute budget, and they analyze how to allocate between feature count and training steps. The team describes adjustments to the sparsity penalty, initialization, and training schedule; with perturbation magnitude controlled, single-feature ablations affect model performance more than random-perturbation controls, supporting features' role in computation. The post also covers attribution sparsity objectives, path analysis, plans for interpretable architectures, and external research.

## Practical use

Useful as a reference for planning SAE compute budgets, comparing training configurations, and designing controlled feature-intervention experiments; it also suggests checking reconstruction quality, sparsity, and downstream behavioral effects together.

## Evidence and limitations

The authors explicitly frame the content as preliminary experiments and ideas. Scaling trends depend on the model, layer, and optimization settings, training changes were not individually ablated, lower SAE loss does not necessarily mean more useful explanations, and the feature-intervention results do not prove the model's computation has been fully recovered.

[Source](https://transformer-circuits.pub/2024/april-update/index.html)
