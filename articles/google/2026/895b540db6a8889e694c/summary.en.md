---
article_id: 895b540db6a8889e694c
source_content_hash: 5a191b46a48c49488bd32a4cff0ca68517e6c2a21e06986f5cc52c648b5b200d
source_summary_hash: c46f78dabbf5499d20f76ce2493f72d2ae46b880089b51b482a48a7678349c00
generated_at: '2026-11-24T06:04:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we used teams of Gemini 4 agents to improve well-known quantum algorithms
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:05:40+00:00'
  input_hash: 45f9c5aab4334ba989e90fa85efc84e95a17f53e71206e802d7b590f5323a1c0
---

# Finding faster quantum algorithms with agents and formal verification

Google DeepMind and Google Quantum AI used multiple independent teams of Gemini 4 agents to search for quantum algorithm improvements, with all results formally verified using the Lean theorem prover; the teams exchanged and compared ideas in virtual meetings every four hours. Reported results include an 11.8x cost reduction for inertial confinement fusion calculations with memory cut from 5,650 to 4,338 error-corrected qubits, an 8x cost reduction for simulating photosensitive molecules, a 2.5x improvement in Cytochrome P450 enzyme simulation with qubit memory reduced from 481 to 333, a 2.57x speedup for a specific Grover algorithm implementation, and a 290x speedup for the arcsin routine. The Lean libraries, problem specifications, and verified solutions are open-sourced on GitHub.

## Practical use

Readers can learn the concrete workflow and quantitative results of using multi-agent collaboration plus formal verification to automatically search for quantum circuit optimizations; the open-source Lean library can be used directly for formal modeling and verification of quantum algorithms.

## Evidence and limitations

All improvements are backed by Lean mathematical proofs rather than measurements on quantum hardware. The official blog notes that the algorithms still require resources beyond what the first error-corrected quantum computers can deliver, so the improvements are at the level of algorithm resource estimates and have not yet been applied in real scientific simulations.

[Source](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification)
