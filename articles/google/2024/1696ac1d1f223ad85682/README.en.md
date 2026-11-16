# FermiNet: Deep learning for quantum physics and chemistry from first principles

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-08-22

The blog introduces FermiNet (Fermionic Neural Network), published by DeepMind in 2020, a neural network architecture antisymmetric under electron exchange, designed to represent quantum wavefunctions of many-electron systems. Combined with variational Monte Carlo (VMC), FermiNet captured 97%–99.8% of the correlation energy on first-row atoms and molecules up to 30-electron bicyclobutane, and outperformed coupled cluster baselines on stretched-bond benchmarks N2 and H10. A follow-up published in Science in August 2024 proposes a new method for excited states, achieving a 4 meV mean absolute error on the carbon dimer.

## Practical use

Helps computational physics and chemistry researchers understand how to represent antisymmetric wavefunctions with neural networks and train them via VMC; the code is open-sourced for reproduction and extension to atomic and molecular energy problems.

## Evidence and limitations

Results are research-report figures, with accuracy measured as fraction of correlation energy captured and relative benchmark comparisons; the excited-state method is benchmark-validated but the blog reports no real chemical applications; the blog does not claim readiness for production-scale materials design workflows.

[Source](https://deepmind.google/blog/ferminet-quantum-physics-and-chemistry-from-first-principles)
