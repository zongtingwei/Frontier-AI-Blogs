# Circuits Updates - June 2024

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The article reports replication experiments on Gated SAE and TopK SAE: both improve the tradeoff between active feature count and reconstruction error over standard sparse autoencoders, while limited human blind evaluation found no clear interpretability differences, though high-K settings produced more hard-to-explain dense features. It also reviews attribution interventions, task-level dictionary evaluation, and multi-dimensional features, stressing that reconstruction metrics cannot substitute for tests of understanding model mechanisms.

## Practical use

Serves as a reference for choosing SAE training methods, inspecting dense features, and designing evaluations, especially the reminder to combine human interpretation, automated scoring, and task interventions rather than only optimizing reconstruction error.

## Evidence and limitations

It is a preliminary research update; human blind evaluation covered only 100 features, and automated scoring may be affected by low-activation distributions. Low error does not prove a better feature basis, and some conclusions depend on sparsity settings.

[Source](https://transformer-circuits.pub/2024/june-update/index.html)
