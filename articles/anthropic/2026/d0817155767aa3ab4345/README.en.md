# Designing more efficient quantum circuits with Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-16

The research had Claude Mythos 5 optimize eight classes of foundational quantum computing modules within a feedback loop of circuit generation, correctness checking, and resource scoring. The model derived a reversible divsteps method that requires no saved branch history and validated key conclusions with numerical tests and Lean, producing designs that span different qubit and gate count tradeoffs. It also switched to Berlekamp-Massey decoding, reconstructed temporary information, and configured storage according to allowed error rates, cutting DQI decoder gate counts to about one-twelfth of previous schemes.

## Practical use

Demonstrates an optimization workflow suited to codifiable, verifiable research problems with clearly defined costs, and offers algorithmic references for intermediate state reconstruction in reversible computing and space-time resource tradeoffs.

## Evidence and limitations

The results are mainly circuit designs and resource estimates, not demonstrated speedups on actual quantum hardware, and some designs tolerate roughly a one-in-ten-thousand failure rate. The research included initial task design and occasional human expansion prompts, and jointly optimizing an entire machine remains a concept.

[Source](https://www.anthropic.com/research/designing-efficient-quantum-circuits)
