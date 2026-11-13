# Evaluating feature steering: A case study in mitigating social biases

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-10-25

The study steered 29 social-bias-related features in Claude 3 Sonnet and checked effects with bias and capability benchmarks: within a steering range of roughly -5 to 5, capability loss was small, but performance dropped markedly beyond it. Neutrality and multi-perspective features reduced bias scores across nine BBQ dimensions, though some features also caused unintended cross-domain effects, showing intervention outcomes are hard to predict from feature activation context alone.

## Practical use

Provides an evaluation approach for internal model interventions: check targeted bias, off-target effects, and general capability together, rather than treating interpretable feature names as direct behavioral controls.

## Evidence and limitations

Only a small number of features and limited evaluations were studied, with noise from sampling each question 10 times; static multiple-choice tests do not represent fairness in open-ended settings, and the work does not show feature steering is ready for reliable deployment.

[Source](https://www.anthropic.com/research/evaluating-feature-steering)
