# Decoupling Neural Network Training with Synthetic Gradients

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-08-29

The blog introduces Decoupled Neural Interfaces (DNI), which use models that predict error gradients from local activations so modules need not wait for full backpropagation before updating, enabling asynchronous and distributed training. In the paper's experiments, a CIFAR-10 convolutional network decoupled at every layer matched backpropagation accuracy. On Penn Treebank character prediction, an eight-step DNI RNN captured the long-term dependency of a 40-step model, with the official report stating it trained twice as fast in both data and wall-clock time on a desktop with one GPU.

## Practical use

It is relevant to training bottlenecks in modular networks, truncated BPTT, and hierarchical RNNs, and to assessing lightweight gradient predictors as a way to make updates independent.

## Evidence and limitations

DNI does not eliminate true gradient information; it propagates more slowly through synthetic-gradient model losses. The findings concern specific tasks and configurations in the paper and do not guarantee equal accuracy or speedups for every architecture.

[Source](https://deepmind.google/blog/decoupled-neural-interfaces-using-synthetic-gradients)
