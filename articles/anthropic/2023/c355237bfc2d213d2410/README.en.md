# Anthropic uses dictionary learning to decompose language models into interpretable features (introducing the Towards Monosemanticity blog post)

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-10-05

This post introduces Anthropic's paper "Towards Monosemanticity: Decomposing Language Models With Dictionary Learning." Since individual neuron activations lack a consistent correspondence with model behavior, the team used dictionary learning to decompose one layer of a small transformer with 512 neurons into more than 4000 features representing patterns such as DNA sequences, legal language, HTTP requests, and Hebrew text. Blind human ratings and automated feature descriptions generated and verified by a large model both showed features are more interpretable than neurons, manually activating features predictably changed model behavior, and features were largely consistent across models.

## Practical use

Explains how features as a unit of analysis bypass the barrier of uninterpretable neurons, offering an entry point for mechanistic interpretability research, model monitoring, and targeted intervention; the blog links to the paper for details.

## Evidence and limitations

Results were validated only on a small model, and the blog notes scaling to frontier models remains an unsolved challenge; there is a trade-off between the number of features and interpretive precision, and this is an early-stage research result, not evidence of achieved safety certification for large models.

[Source](https://www.anthropic.com/research/decomposing-language-models-into-understandable-components)
