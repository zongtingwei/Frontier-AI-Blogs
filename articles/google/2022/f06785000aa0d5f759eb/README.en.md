# Unlocking High-Accuracy Differentially Private Image Classification Through Scale

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-06-17

The blog describes changes to training procedures and model architectures that improve gradient behavior, allowing DP-SGD to efficiently train much deeper differentially private image classifiers than previously expected. At ε=8, private CIFAR-10 training without additional data improved by approximately 10% over prior work, while private fine-tuning after pre-training on a separate internal dataset achieved 86.7% top-1 accuracy on ImageNet. A JAX implementation was released at the time to support replication.

## Practical use

The work can inform training designs that combine formal privacy guarantees with classification accuracy and provides a basis for reproducing the CIFAR-10 and ImageNet experiments or studying other privacy budgets.

## Evidence and limitations

The results are limited to the reported datasets, architectures, pre-training conditions, and settings such as ε=8. ImageNet fine-tuning relied on internal pre-training data disjoint from ImageNet, and the paper must be consulted for other ε values and datasets.

[Source](https://deepmind.google/blog/unlocking-high-accuracy-differentially-private-image-classification-through-scale)
