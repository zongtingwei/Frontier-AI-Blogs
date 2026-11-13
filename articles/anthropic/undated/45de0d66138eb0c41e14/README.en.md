# Distributed Representations: Composition & Superposition

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Using binary-neuron encodings of color and shape, the article distinguishes two forms of distributed representation: composition, where independent features build objects and support cross-compositional generalization, and superposition, where limited neurons hold more features at the cost of harder linear readout. The authors argue the two compete for limited representational capacity, but sparse activation allows limited amounts of both to coexist, and caution that a linear probe predicting some attribute does not mean the model internally uses that attribute as a separate feature.

## Practical use

Helps readers distinguish the sources of representational compression versus compositional generalization, and offers conceptual grounding for interpreting linear-probe results and studying feature sparsity.

## Evidence and limitations

This is an informal discussion based on simplified binary encodings, claims no conceptual originality, and is not comprehensive empirical validation of real networks' representational structure.

[Source](https://transformer-circuits.pub/2023/superposition-composition/index.html)
