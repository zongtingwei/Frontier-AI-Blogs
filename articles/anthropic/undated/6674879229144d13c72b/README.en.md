# Circuits Updates - February 2024

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This research note discusses ultra-low-density features in sparse autoencoders, proposing that their converging encoding directions relate to weakly activating neurons, pre-encoding bias, and the L1 penalty, and records experiments on optimizer, normalization, and learning-rate adjustments. The authors also report that an implementation bug in ghost grads unexpectedly improved training loss, and that while a tanh penalty improved the sparsity/loss-recovery tradeoff, it produced more high-frequency, hard-to-interpret features, so that direction was shelved.

## Practical use

Offers failure analysis and ablation leads for sparse autoencoder training, reminding researchers to check reconstruction metrics, feature survival, and interpretability together rather than optimizing loss alone.

## Evidence and limitations

The authors explicitly frame this as preliminary experimentation; the note states views on Beta1, pruning, and ghost grads changed in later updates. Single-layer model gains cannot be directly extrapolated to large models.

[Source](https://transformer-circuits.pub/2024/feb-update/index.html)
