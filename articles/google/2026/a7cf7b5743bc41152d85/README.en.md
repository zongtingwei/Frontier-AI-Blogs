# Google demonstrates magic state cultivation on its Willow processor, opening a quantum computing bottleneck

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-15

The blog reports that Google Quantum AI experimentally demonstrated "magic state cultivation" on its Willow processor: injecting a noisy state into a small chip region and running coordinated measurements to filter errors, the protocol reduced errors about 40x versus un-cultivated states and achieved T-states with a record 99.99% logical fidelity, published in Science. The team overcame lab noise from electrical equipment drift and temperature variation that invalidated their benchmark, inventing a new benchmarking technique that uses cultivation to measure itself, and showed grafting of states from a distance-3 color code to a distance-5 surface code. Magic states were previously estimated to consume up to 95% of a quantum computer's capacity, making this a key bottleneck.

## Practical use

Explains the magic state bottleneck, the cultivation protocol's experimental details, and the color/surface code grafting scheme — relevant to quantum error correction researchers and engineering teams.

## Evidence and limitations

The 40x error reduction and 99.99% fidelity come only from this experimental setup on the Willow processor; the blog states larger-scale demonstrations are still needed for practical quantum computing, with many technical challenges remaining.

[Source](https://blog.google/innovation-and-ai/models-and-research/quantum-computing/magic-state-cultivation-quantum-computing)
