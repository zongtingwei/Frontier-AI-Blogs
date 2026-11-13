# Circuits Updates - January 2025

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Anthropic shares configurations for training sparse autoencoders and crosscoders, using JumpReLU, a tanh sparsity penalty, and a pre-act loss targeting inactive features to reduce dead features. The writeup covers weight and bias initialization, data-scale normalization, Adam optimization, gradient clipping, gradual sparsity-penalty ramping, and end-of-training learning-rate decay. The authors also describe post-training normalization of decoder column norms to simplify feature analysis.

## Practical use

Offers a concrete starting point for training sparse feature models, particularly on handling dead features, initializing activation densities, unifying cross-dataset scales, and loss-weight scheduling.

## Evidence and limitations

The authors have not fully ablated all design choices, and the configuration is not proven optimal or universally effective. The page has corrected the initialization range, and the sparsity penalty coefficient is described inconsistently as roughly 10 and a default of 20, so readers should check context when reproducing.

[Source](https://transformer-circuits.pub/2025/january-update/index.html)
