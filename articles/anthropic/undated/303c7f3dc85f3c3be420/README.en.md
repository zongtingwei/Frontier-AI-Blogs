# Circuits Updates – October 2026

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This research brief introduces the J++ lens: to address noise contaminating the average Jacobian matrix in J-lens, it first clusters activations at each layer, fits Jacobians per cluster, then combines them with learned weights. The method also incorporates R-lens's per-layer relevance propagation and pseudo-readout token filtering while keeping a single linear map per layer; the team reports it more reliably reveals intermediate latents involved in reasoning on the tasks tested, and has released code, lenses, and an interactive demo.

## Practical use

Useful for researchers studying model intermediate representations to learn how to filter noisy gradients, and as an implementation reference for J-lens replacement components.

## Evidence and limitations

The authors explicitly frame this as preliminary research communication; the page gives no evaluation scale, specific scores, or model coverage, so readout results cannot be taken as a complete explanation of model reasoning.

[Source](https://transformer-circuits.pub/2026/october-update/index.html)
