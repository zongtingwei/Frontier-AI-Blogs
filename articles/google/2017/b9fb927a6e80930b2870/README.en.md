# Interpreting deep neural networks using cognitive psychology: a shape bias case study

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-06-27

The blog introduces DeepMind's ICML-accepted paper using cognitive psychology experiments to study the 'black-box' problem of deep networks. The case study measured the 'shape bias' of Matching Networks and an Inception baseline on a one-shot word learning task: like human children, these networks strongly tended to match labels by object shape rather than colour or texture. The study also found the shape bias emerges gradually during early training, and that bias levels differ across random seeds, meaning networks with equal performance may rely on different inductive biases.

## Practical use

Demonstrates how classic cognitive psychology paradigms (such as shape bias measurement) can be borrowed to probe inductive biases inside neural networks, offering a reusable behavioural evaluation approach for interpretability research.

## Evidence and limitations

Conclusions are based on an image classification task and specific architectures; the blog stresses conclusions require a large sample of trained models, and no causal link is established between the shape bias and one-shot learning performance.

[Source](https://deepmind.google/blog/interpreting-deep-neural-networks-using-cognitive-psychology)
