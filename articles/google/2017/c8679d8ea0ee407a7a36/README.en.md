# DeepMind Open Sources Sonnet, a TensorFlow Neural Network Library

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-04-07

The blog announces the open sourcing of Sonnet, then a TensorFlow-based library using object-oriented modules and automatic variable reuse on subsequent calls to the same module. It supports submodules declared internally or supplied at construction, plus utilities for arbitrarily nested Tensor structures that simplify changing RNN state representations. Sonnet models can be mixed with raw TensorFlow and other high-level libraries. DeepMind notes that an earlier paper release contained a preliminary version and planned to synchronize the repository with its internal version.

## Practical use

It documents early high-level TensorFlow module design, particularly transparent variable sharing, hierarchical submodule reuse, and nested-Tensor utilities for organizing research code and modifying experiments.

## Evidence and limitations

This is a historical release within the TensorFlow ecosystem of that time, not a guarantee of current compatibility, maintenance, or availability. No benchmarks are provided, and the training-speed observation concerns DeepMind's broader move to TensorFlow.

[Source](https://deepmind.google/blog/open-sourcing-sonnet-a-new-library-for-constructing-neural-networks)
