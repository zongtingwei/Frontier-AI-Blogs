---
article_id: d0817155767aa3ab4345
source_content_hash: 12074d8a92bffdd4c7967462ac73e715501814ae2aa9cb1713a3cf76a60eaef9
source_summary_hash: 8ccc00f7c32f5fce34d89c988f134329d122a5b6c2833b2cbae0d91da1604076
generated_at: '2026-12-13T12:40:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Across eight computational primitives—the basic routines that larger
  quantum algorithms are built from—for chemistry, optimization, quantum simulation,
  number theory, and numerical computing
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:20+00:00'
  input_hash: 80cc8b3d6fa58a1326cdfe15b64da8e5300af26020b0564b3d6e39b0942c15f7
---

# Designing More Efficient Quantum Circuits with Claude

Anthropic had Claude Mythos 5 autonomously optimize quantum circuits in a closed loop: it proposes circuits, which are validated by an external evaluation program and scored by qubit count times gate count. For modular inverse computation, Claude spent 53 hours deriving a reversible divsteps implementation that does not store branch history, verified with a Lean proof and large-scale numerical simulation; compared to the previous smallest design, one set of new circuits uses 12% more qubits but 17x fewer gates. For Reed-Solomon decoding in DQI, Claude switched to the Berlekamp-Massey method and restructured temporary values, reducing gate count by roughly 12x versus Google's earlier construction.

## Practical use

Illustrates the reversibility and space-time tradeoff constraints of quantum circuit design, plus a concrete workflow for AI-driven joint optimization across algorithms, circuit architecture, and resource budgets—useful as a methodological reference for quantum algorithm implementation.

## Evidence and limitations

Results come from external program validation, numerical simulation, and Lean formal proofs, i.e., theoretical design and simulation only, with no runs on real quantum hardware; the self-reported efficiency gains have not been independently replicated; quantum computers remain at an early stage of hundreds to thousands of qubits, and the cited applications (such as catalyst design) depend on future fault-tolerant machines.

[Source](https://www.anthropic.com/research/designing-efficient-quantum-circuits)
