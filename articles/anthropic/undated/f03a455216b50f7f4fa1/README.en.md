# Softmax Linear Units

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The research proposes the SoLU activation function, followed by LayerNorm, keeping loss and downstream performance roughly at baseline in the Transformers tested. In randomized blind review, the share of MLP neurons quickly given plausible explanations rose from about 35% to 60% in models with one to forty layers, but the gain weakened markedly in a sixty-four-layer model. The study also found LayerNorm may restore suppressed distributed features, meaning more interpretable neurons does not imply superposition has been eliminated.

## Practical use

A proof of concept for architecture design aimed at mechanistic interpretability, plus leads for studying how MLPs handle token identification in early layers, abstract concepts in middle layers, and output transformations in late layers.

## Evidence and limitations

Human quick judgments are not rigorous verification, and systematic negative-example checks are missing; results are limited to specific architectures and data, gains on larger models are uncertain, and hidden features may still hinder full mechanistic understanding.

[Source](https://transformer-circuits.pub/2022/solu/index.html)
