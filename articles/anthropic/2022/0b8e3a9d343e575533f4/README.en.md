# Softmax Linear Units

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-06-17

The research replaces the activation function with a Softmax Linear Unit (SoLU) and, via randomized and blinded experiments, finds a markedly higher fraction of MLP-layer neurons that correspond to human-understandable concepts, phrases, or categories on quick inspection, at little or no performance cost. The authors also report evidence supporting the superposition hypothesis: some features become more interpretable, possibly accompanied by other features being hidden and becoming harder to interpret.

## Practical use

A research reference for exploring how architecture choices affect neuron interpretability, and a reminder to inspect both visible features and hidden information.

## Evidence and limitations

More human-understandable neurons does not equal overall model transparency; the abstract retains cautious judgments about performance cost and feature-hiding mechanisms and provides no complete quantitative results.

[Source](https://www.anthropic.com/research/softmax-linear-units)
