# Circuits Updates - August 2024

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This research update proposes two automated interpretability evaluations: having Claude judge, from activation examples, which feature among contrastive prompts is active, and which feature corresponds to the queried examples. Using these, the authors compare six sparse autoencoders and find that the non-vanilla variants overall outperform the standard L1 variant, though their differences are hard to reliably distinguish. A second set of preliminary experiments injects feature decoder vectors to get the model to explain features; this works better for simple concepts in early layers and is less reliable for complex concepts and larger models.

## Practical use

Offers SAE researchers a semantic evaluation approach beyond sparsity and reconstruction error, and shows feature-injection explanations can complement other methods.

## Evidence and limitations

The authors explicitly frame the results as preliminary; the evaluations cover only part of interpretability and rely on Claude's judgments. External methods were not rigorously reproduced under original settings, the JumpReLU reproduction discrepancy remains unresolved, and injected explanations are sensitive to scale.

[Source](https://transformer-circuits.pub/2024/august-update/index.html)
