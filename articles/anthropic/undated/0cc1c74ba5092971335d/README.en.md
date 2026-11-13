# Privileged Bases in the Transformer Residual Stream

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The article investigates why the Transformer residual stream shows unusually large activations on specific coordinates, using per-token cross-coordinate kurtosis and random rotation tests to probe basis preference. In a roughly 200M-parameter model, experiments modifying normalization and separating computation from residual-stream bases show the model trains and runs fine without such preference, with heavy-tailed behavior closer to the computation basis. The authors therefore reject LayerNorm and floating-point precision as primary explanations, tentatively naming Adam's per-dimension normalization as the strongest candidate mechanism.

## Practical use

Provides kurtosis and rotation experiment approaches for studying coordinate dependence in representations, and helps distinguish structures needed by model function from coordinate preferences produced by training.

## Evidence and limitations

Experiments focus on a specific model and training setup; causality is not yet confirmed by swapping optimizers or rotating Adam states alone. Kurtosis near 3 also cannot sufficiently prove the absence of a privileged basis.

[Source](https://transformer-circuits.pub/2023/privileged-basis/index.html)
