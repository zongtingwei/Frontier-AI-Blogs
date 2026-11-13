# Tracing model outputs to the training data

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-08-08

The article describes using influence functions to trace model outputs back to influential training samples, scaled to 52-billion-parameter models. Comparisons across pretraining scales show that larger models' influential samples lean toward abstract thematic connections with stronger cross-lingual influence; influence typically follows a power-law distribution but is not determined by only a few samples. The study also analyzes how influence is distributed across network layers, finding that for specific queries, lower and upper layers attend more to wording while middle layers favor abstract themes.

## Practical use

Offers an analytical approach to distinguishing surface text overlap from conceptual generalization, and connects training-data attribution research with the study of internal network mechanisms.

## Evidence and limitations

The research focuses on pretraining models, with extension to fine-tuning left as future work; influence scores are approximate estimates, the observed distributions cannot prove no memorization exists in any outputs, and role-play text cannot be taken as evidence of genuine model intent.

[Source](https://www.anthropic.com/research/influence-functions)
