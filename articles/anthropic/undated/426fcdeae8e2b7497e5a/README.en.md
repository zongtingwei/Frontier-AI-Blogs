# Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The research scales sparse autoencoders to a middle-layer residual stream of Claude 3 Sonnet, training dictionaries of roughly 1 million, 4 million, and 34 million features, guided by scaling laws for compute allocation. It finds abstract features spanning languages, modalities, and code semantics, with sampled automated evaluations showing higher average interpretability than single neurons. Feature steering can change outputs, and attribution and ablation case studies reveal some intermediate computation, but these results do not yet prove the features can be used for reliable model safety assurance.

## Practical use

Gives researchers methods for feature extraction in large models, semantic verification, targeted search, and causal intervention, and shows why attribution and ablation should complement—not replace—judging feature importance by activation strength.

## Evidence and limitations

The work covers one middle layer of a single model, and feature extraction is far from complete; training loss is only a proxy for interpretability. Steering often operates outside natural activation ranges, and the existence of safety-relevant features does not imply the model has malicious goals or would act on them in normal operation.

[Source](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html)
