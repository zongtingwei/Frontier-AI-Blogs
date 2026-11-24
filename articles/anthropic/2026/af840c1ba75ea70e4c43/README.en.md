# Returning to the Neuron Basis for Interpretability, Part 1: Answering Three Objections

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-23

The post revisits three observations that led interpretability research to abandon a neuron basis: polysemantic neurons, cross-layer representational drift, and distributedly stored facts. Using J-lens readouts of each MLP neuron's output vector written to the residual stream plus intervention experiments, it finds that a single activation contributing two unrelated concepts occurs in about 1% or fewer of sampled cases; neuron output vectors keep roughly the same meaning across most layers; and tracking 18 facts in Llama-3.1-8B-Instruct shows facts travel multiple paths and require removing 44 to 273 neurons to erase, but the involved neurons remain fact-related and readable.

## Practical use

Helps explain why neuron-based explanations and analysis remain feasible, and informs the design of fact-editing and unlearning methods—for example, the post notes that editing mid-layer topic tokens misses book-author facts because answers are added in later layers.

## Evidence and limitations

Results cover four models from 8B to 32B parameters with no scaling study; J-lens readability is only a proxy for interpretability with known flaws; ablations show which neurons are necessary, not sufficient.

[Source](https://alignment.anthropic.com/2026/neuron-basis-theory)
