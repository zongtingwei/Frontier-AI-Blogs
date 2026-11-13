# Stage-Wise Model Diffing

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The article proposes fine-tuning sparse autoencoder dictionaries in stages to track feature changes along two paths—changing data versus changing the model—in order to separate the effects of data changes from model fine-tuning. On deliberately trained sleeper agents, the team located features related to hate outputs and code vulnerabilities, validated via feature steering or ablation. Experiments show the method enriches target features, but data-only changes can also produce candidate signals, so further verification is needed and feature rotation cannot be taken directly as a malicious mechanism.

## Practical use

Gives researchers who hold pre- and post-fine-tuning checkpoints plus corresponding training data a method for tracing newly added behavior and screening candidate features for verification.

## Evidence and limitations

The work is still exploratory and depends on matched training data and checkpoints of the same model; narrow tasks, representational drift, and dictionary fine-tuning artifacts limit generalization, and automated labeling has false positives and false negatives.

[Source](https://transformer-circuits.pub/2024/model-diffing/index.html)
