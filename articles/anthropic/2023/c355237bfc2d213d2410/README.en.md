# Decomposing language models into understandable components

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-10-05

The article introduces using dictionary learning to decompose neuron activations into more interpretable features: in a small Transformer, a layer with 512 neurons was split into over 4,000 features corresponding to patterns like DNA sequences and legal language. Blind reviews and automated interpretability tests showed the features are more understandable than individual neurons, and artificially activating features produced predictable behavioral changes, offering initial evidence for analyzing and steering model behavior from within.

## Practical use

Good for building a basic understanding of mechanistic interpretability, understanding why linear combinations of neurons may be better analysis units than isolated neurons, and how interventions can test explanations.

## Evidence and limitations

The experimental success was limited to small models; scaling to larger, more complex frontier models remains a future challenge. Feature interpretability and targeted intervention results do not mean the model is fully understood, nor do they directly prove model safety.

[Source](https://www.anthropic.com/research/decomposing-language-models-into-understandable-components)
