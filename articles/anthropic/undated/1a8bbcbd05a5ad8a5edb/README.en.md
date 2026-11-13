# Sparse mixtures of linear transforms

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The article proposes replacing a model's MLP layers with sparse mixtures of linear transforms (MOLT), describing computation via conditionally activated low-rank transforms, combined with sparse autoencoders to explain layer-to-layer representation changes. In preliminary experiments, MOLT beat transcoders on reconstruction error and compute efficiency in Claude 3.5 Haiku's middle layers, and a separate eighteen-layer model experiment showed higher Jacobian correlation. The authors also demonstrate annotating transforms onto attribution graphs, with worked examples of language translation and addition.

## Practical use

Offers researchers a computation representation alternative to per-feature decomposition, with referenceable mixture-of-ranks design, mechanism faithfulness evaluation, and attribution graph integration.

## Evidence and limitations

This is an unfinished research update; reconstruction and Jacobian experiments used different models, some transforms remain hard to interpret, compositional representation capability is unverified, and overall superiority over transcoders is not established.

[Source](https://transformer-circuits.pub/2025/bulk-update/index.html)
