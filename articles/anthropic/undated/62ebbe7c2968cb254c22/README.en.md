# Insights on Crosscoder Model Diffing

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This research update finds that model-specific features extracted by Crosscoders tend to be higher-frequency and more polysemantic. Toy models suggest that with limited feature capacity, competition for shared features may force specific features to carry more information. The authors mitigate the competition by designating a small set of shared features with low sparsity penalties, extracting more interpretable specific features in comparisons of base versus fine-tuned models and ordinary assistants versus latent agents, though the reason the number of specific features is symmetric is not fully understood.

## Practical use

Offers a loss function adjustment reference for model diffing and reminds researchers to distinguish a specific feature's polysemanticity and activation frequency from genuine behavioral differences.

## Evidence and limitations

This is preliminary research with validation concentrated on specific model pairs and synthetic settings. Interpretable features corresponding to expected behavior does not prove capture of real mechanistic differences, let alone reliable safety detection capability.

[Source](https://transformer-circuits.pub/2025/crosscoder-diffing-update/index.html)
