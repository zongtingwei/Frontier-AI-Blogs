# Finding faster quantum algorithms with agents and formal verification

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-23

Google DeepMind and Google Quantum AI used multiple independent teams of Gemini 4 agents to search for quantum algorithm improvements, with all results formally verified using the Lean theorem prover; the teams exchanged and compared ideas in virtual meetings every four hours. Reported results include an 11.8x cost reduction for inertial confinement fusion calculations with memory cut from 5,650 to 4,338 error-corrected qubits, an 8x cost reduction for simulating photosensitive molecules, a 2.5x improvement in Cytochrome P450 enzyme simulation with qubit memory reduced from 481 to 333, a 2.57x speedup for a specific Grover algorithm implementation, and a 290x speedup for the arcsin routine. The Lean libraries, problem specifications, and verified solutions are open-sourced on GitHub.

## Practical use

Readers can learn the concrete workflow and quantitative results of using multi-agent collaboration plus formal verification to automatically search for quantum circuit optimizations; the open-source Lean library can be used directly for formal modeling and verification of quantum algorithms.

## Evidence and limitations

All improvements are backed by Lean mathematical proofs rather than measurements on quantum hardware. The official blog notes that the algorithms still require resources beyond what the first error-corrected quantum computers can deliver, so the improvements are at the level of algorithm resource estimates and have not yet been applied in real scientific simulations.

[Source](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification)
