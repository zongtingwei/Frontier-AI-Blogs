# Characterizing Interference Weights in a Tiny Language Model

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The study decomposes a one-layer transformer into virtual weights between tokens, positions, features, and outputs, using Fisher effectiveness to measure output impact and post-ablation loss change to classify weights as helpful or harmful. Experiments find that large weights do not necessarily carry useful computation, while the most effective weights are mainly helpful; deleting the least effective 70% of virtual weights increased test loss by only about 0.01 nats. Still, the unfolded model retains many helpful connections, and the authors suggest obtaining a sparse, interpretable global computational structure may require a better representation basis.

## Practical use

Offers concrete methodology for circuit analysis: combining output impact with ablation loss to select connections, avoiding inferring function from weight magnitude alone, and checking fidelity via post-pruning test loss.

## Evidence and limitations

Evidence comes from a single small, normalization-free one-layer model; some metrics involve approximations, and transcoder reconstruction error is kept separate and unscored. Effectiveness cannot fully separate helpful from harmful connections, and the methods are hard to scale directly to frontier models; pruning virtual weights is not equivalent to compressing the original model's parameters.

[Source](https://transformer-circuits.pub/2026/interference_effectiveness_helpfulness/index.html)
