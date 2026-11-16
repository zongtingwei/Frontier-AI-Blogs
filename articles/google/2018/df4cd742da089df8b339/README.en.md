# Measuring abstract reasoning in neural networks

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-07-11

This blog describes a DeepMind study that builds a matrix-problem generator inspired by human IQ tests, constraining abstract factors (e.g., applying the 'progression' relation to color versus size) differently in training and test sets to systematically probe generalization. The best-performing Wild Relation Network (WReN) achieved over 75% absolute performance under the same-distribution regime and generalized notably well on interpolation and unfamiliar combinations of known relations, but performed much worse on extrapolation and entirely new attributes; models also trained to predict the 'reason' for answers generalized better.

## Practical use

Provides an experimental paradigm and a publicly released dataset for evaluating abstract reasoning and generalization in neural networks, useful for designing held-out generalization tests and comparing architectures across regimes.

## Evidence and limitations

Conclusions come from specific synthetic matrix tasks; networks performed poorly in almost all extrapolation and unfamiliar-attribute cases, and the blog explicitly cautions against drawing universal conclusions about generalization.

[Source](https://deepmind.google/blog/measuring-abstract-reasoning-in-neural-networks)
