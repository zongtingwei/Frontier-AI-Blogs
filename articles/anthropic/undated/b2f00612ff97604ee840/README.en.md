# Circuits Updates – May 2026

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This article explores why features with similar activation examples and direct output tendencies can have different effects on model behavior, and proposes viewing downstream connections via TWERA ranking combined with co-activation statistics. Across 10 groups of 3–5 candidate features each, Opus 4.7 predicted which feature intervention would change a response; with full descriptions provided, the mean normalized rank of the correct feature dropped from 0.457 (activation examples only) to 0.355. Intervention case studies on color responses and a simulated blackmail scenario further demonstrate the discriminating value of downstream connections.

## Practical use

Offers a reference for feature interpretation, intervention candidate selection, and model auditing: beyond observing when a feature activates, also examine which downstream computations it connects to form more targeted behavioral hypotheses.

## Evidence and limitations

This is preliminary research with few candidate groups selected under specific conditions; improved ranking does not imply high prediction accuracy or a complete causal explanation. The blackmail result comes from manual feature intervention in a specific simulated scenario and cannot be generalized to model behavior in natural use.

[Source](https://transformer-circuits.pub/2026/may-update/index.html)
