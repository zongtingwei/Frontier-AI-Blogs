# Designing More Efficient Quantum Circuits with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-16

Anthropic had Claude Mythos 5 autonomously optimize quantum circuits in a closed loop: it proposes circuits, which are validated by an external evaluation program and scored by qubit count times gate count. For modular inverse computation, Claude spent 53 hours deriving a reversible divsteps implementation that does not store branch history, verified with a Lean proof and large-scale numerical simulation; compared to the previous smallest design, one set of new circuits uses 12% more qubits but 17x fewer gates. For Reed-Solomon decoding in DQI, Claude switched to the Berlekamp-Massey method and restructured temporary values, reducing gate count by roughly 12x versus Google's earlier construction.

## Practical use

Illustrates the reversibility and space-time tradeoff constraints of quantum circuit design, plus a concrete workflow for AI-driven joint optimization across algorithms, circuit architecture, and resource budgets—useful as a methodological reference for quantum algorithm implementation.

## Evidence and limitations

Results come from external program validation, numerical simulation, and Lean formal proofs, i.e., theoretical design and simulation only, with no runs on real quantum hardware; the self-reported efficiency gains have not been independently replicated; quantum computers remain at an early stage of hundreds to thousands of qubits, and the cited applications (such as catalyst design) depend on future fault-tolerant machines.

[Source](https://www.anthropic.com/research/designing-efficient-quantum-circuits)
