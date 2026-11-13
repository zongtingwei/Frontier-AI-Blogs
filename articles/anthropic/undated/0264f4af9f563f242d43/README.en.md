# Using Dictionary Learning Features as Classifiers

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Using harmfulness classification of bioweapons-related prompts as a test case, the article compares dictionary learning feature classifiers with classifiers on raw activations, finding features perform comparably or better on some synthetic and cross-lingual or encoded data, but no consistent advantage on human expert data. Feature interpretability helped identify a spurious correlation between academic writing format and the benign label, showing both classifier types are susceptible to it; training label format, domain data proportion, and context pooling all affect results.

## Practical use

A useful research reference for interpretable classifiers and dataset auditing: use features to locate spurious correlations while keeping raw activations as a strong baseline, and evaluate out-of-distribution and expert-constructed data separately.

## Evidence and limitations

The authors explicitly position this as preliminary experiments; it relies mainly on synthetic data with a small human dataset, and benefits vary with model and aggregation method. Interpretability does not guarantee robustness and no real-world bioweapon risk mitigation is demonstrated.

[Source](https://transformer-circuits.pub/2024/features-as-classifiers/index.html)
