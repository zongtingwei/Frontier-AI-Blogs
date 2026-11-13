# Sparse Crosscoders for Cross-Layer Features and Model Diffing

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The research introduces sparse crosscoders that simultaneously read and reconstruct activations from multiple layers or models, using shared features to describe cross-layer structure and model differences. Experiments on an 18-layer model show better evaluation loss than per-layer sparse autoencoders at the same total feature count and a more concise overall activation representation, though reaching equal loss requires more training compute. A preliminary comparison of Claude 3 Sonnet and its base model isolated shared and model-specific features, but most specific features remain hard to interpret.

## Practical use

Provides methodological reference for studying cross-layer feature drift, fine-tuning-induced representational changes, and model scale differences, and helps distinguish dictionary feature efficiency, training compute efficiency, and overall representational sparsity.

## Evidence and limitations

The authors explicitly position it as preliminary research without systematic validation of feature interpretability. Simplified causal graphs may diverge from original model mechanisms, and cross-layer correlation structure alone cannot prove cross-layer superposition.

[Source](https://transformer-circuits.pub/2024/crosscoders/index.html)
