# Learning Sparse Neural Networks Through L0 Regularization

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-12-04

The abstract proposes an L0 regularization method that drives some weights to exactly zero during training to learn sparse network structures. To handle the non-differentiability of the L0 norm, the method introduces non-negative stochastic gates and exploits the differentiability of the expected L0 norm with respect to gate distribution parameters. The authors further construct the hard concrete distribution so gate parameters and network parameters can be jointly learned via stochastic gradient descent, with implications for conditional computation.

## Practical use

Offers a technical entry point for training-time pruning, learnable network structure, and conditional computation, centered on converting discrete sparsity choices into an optimizable expectation.

## Evidence and limitations

Only the abstract is available. Although experiments are mentioned, no datasets, sparsity levels, speedups, or generalization gains are given, so deployment benefits cannot be confirmed from this content.

[Source](https://openai.com/index/learning-sparse-neural-networks-through-l0-regularization)
