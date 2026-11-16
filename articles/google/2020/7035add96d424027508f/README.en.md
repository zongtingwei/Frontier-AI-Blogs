# qsim: An Open-Source Simulator for Developing and Testing Quantum Algorithms

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-12-07

The blog introduces qsim, an open-source quantum simulator that helps researchers write and debug quantum algorithms under idealized conditions and prepare experiments for real hardware; Google stated that it could then simulate around 30 qubits on a laptop and up to 40 on Google Cloud. Google used it to test algorithms and processors and, together with Cirq and TensorFlow Quantum, to train quantum machine learning models involving hundreds of thousands of circuits; existing Cirq algorithms could use qsim through a one-line code change in Colab.

## Practical use

The article provides a reference for quantum circuit development, debugging, and benchmarking, and explains how qsim works with tools such as Cirq and TensorFlow Quantum.

## Evidence and limitations

The article describes quantum simulation on classical computers, not additional capabilities of physical quantum hardware. Simulation capacity and speedup are claims made by Google at the time; the article provides no specific hardware configurations, runtimes, or complete benchmarks. Simulation under idealized conditions does not directly establish performance on noisy hardware.

[Source](https://blog.google/innovation-and-ai/products/qsim-explore-quantum-algorithms)
