# Scaling laws and interpretability of learning from repeated data

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-05-21

Researchers trained language models on data that is mostly unique with a small portion repeated many times, finding a pronounced double-descent phenomenon: certain repetition frequencies cause test loss to rise mid-training. In one example, repeating 0.1% of the data 100 times degraded an 800M-parameter model to the performance of a 400M-parameter model. They also observed damage to generalization-related structures such as copying ability and induction heads, proposing that memorization occupying model capacity may explain the degradation.

## Practical use

Provides a reference for evaluating data deduplication and reweighting strategies for high-quality samples, and links performance changes to internal model mechanisms.

## Evidence and limitations

Capacity being consumed by memorization is the authors' proposed mechanistic hypothesis, not an established universal causal explanation; the degree of degradation depends on the repetition frequencies and training setup in the experiments.

[Source](https://www.anthropic.com/research/scaling-laws-and-interpretability-of-learning-from-repeated-data)
