# Quantum Virtual Machine: Simulating Quantum Circuits with Measured Processor Errors

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-07-19

The blog introduces the then freely available Quantum Virtual Machine, which combines measured qubit decay, dephasing, gate and readout errors from Sycamore processors with device connectivity to simulate processor-like output. At the time, it supported Weber and Rainbow, could be deployed from Colab and programmed with Cirq 1.0, and avoided hardware queues; tasks beyond Colab’s simulation capacity could be scaled using additional high-performance computing resources.

## Practical use

The article provides a simulation-tool reference for prototyping, testing and optimizing circuits for near-term quantum hardware, as well as designing quantum programming coursework and iterating before using physical devices.

## Evidence and limitations

QVM output comes from model-based simulation informed by hardware measurements, rather than execution on a physical quantum processor. The article links to comparisons with hardware but gives no error metrics or speedup figures, and simulation scale remains constrained by computing resources.

[Source](https://blog.google/innovation-and-ai/technology/research/our-new-quantum-virtual-machine-will-accelerate-research-and-help-people-learn-quantum-computing)
