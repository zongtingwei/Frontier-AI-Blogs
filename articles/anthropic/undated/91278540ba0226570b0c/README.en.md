# Circuits Updates - October 2025

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Two preliminary studies are reported. In sparse autoencoders from Haiku 3.5 through Sonnet 4.5, researchers found concept features activating across natural language, ASCII, and SVG, and some feature interventions changed the expression or parts of text drawings. A second set of experiments proposes Data Point Initialization (DPI), initializing dictionaries with a mix of true activations and random vectors; in the largest SAE experiment, L0 dropped roughly 17% and reconstruction MSE improved about 4%, with smaller gains for a weak causal crosscoder.

## Practical use

Provides experimental ideas for studying text-visual representations, feature interventions, and sparse dictionary training; DPI only changes initialization and is a training setting worth comparing in replication experiments.

## Evidence and limitations

The authors explicitly frame the results as preliminary lab-communication findings. The vision experiments mainly involve concrete entities; feature activation mechanisms and abstract semantics remain unclear, and improved L0 and reconstruction error do not establish that features are correctly interpreted.

[Source](https://transformer-circuits.pub/2025/october-update/index.html)
