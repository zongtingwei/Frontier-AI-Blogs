# AlphaQubit: Neural-Network Decoding of Quantum Errors

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-11-20

The blog introduces AlphaQubit, a Transformer-based quantum error decoder that uses consistency checks to predict whether a logical qubit has flipped. It was trained on hundreds of millions of simulator examples and fine-tuned with Sycamore experimental samples; on new Sycamore data it made 6% fewer errors than tensor-network methods and 30% fewer than correlated matching, while retaining an advantage on larger simulated systems.

## Practical use

It provides a machine-learning approach for quantum-error-correction research and comparison of decoder accuracy, scaling, and generalization.

## Evidence and limitations

AlphaQubit is still too slow for real-time correction on superconducting processors, and speed, data efficiency, and scaling to millions of qubits remain challenges. Some larger-scale results are simulated and do not establish commercial quantum-computing performance.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/alphaqubit-quantum-error-correction)
