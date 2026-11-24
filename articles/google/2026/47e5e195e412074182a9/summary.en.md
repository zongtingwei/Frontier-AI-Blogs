---
article_id: 47e5e195e412074182a9
source_content_hash: 7d999df0d2c8dfedff6b6674d607cf5256b9e29f9353011b5e656a394b60b403
source_summary_hash: 839f1c913ad3317966e69df3602787bc01126e63f232f0a9d3a644d2bb5d4bae
generated_at: '2026-11-24T06:26:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Sergey Shirobokov1,∗,† , Ben Jaderberg1,∗,† , Katerina Hristova‡,∗
  , George Tsoukalas1,∗ , Johannes Bausch1,∗ ,
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:15+00:00'
  input_hash: 3efad1931d111ee9321809850e502dc424f658bcca29dd41f7a57c17e7a053d4
---

# Discovering Formally Verified Quantum Programs with AI

A technical report describes a quantum program verification library built in the Lean theorem prover, based on classical-quantum Hoare logic (QHL), formalizing correctness (Hoare triples, weakest preconditions) and resource cost (logical qubits times T-gate count, Q·T). Researchers write specification files with 'sorry' placeholders, then Gemini 4 agent teams iteratively search for candidate algorithms and produce machine-verified proofs, collaborating via a shared wiki of verified solutions, reusable lemmas, and dead-end notes plus timed online meetings for unverified conjectures; an external verifier (Lean Comparator) checks each submission against frozen specs to prevent cheat vectors like weakening theorems or adding axioms. Verified results on five problems: parallel Grover search speeds up finding one target by at most 1.22× and all targets by at most 2.57× (in expected parallel query rounds); 25-bit fixed-point arcsin spacetime cost drops from >1.08×10^8 to 3.70×10^5 (about 290×); three scientific applications improve hydrogen alpha-particle stopping power for inertial confinement fusion by 11.8× (4,338 qubits), C23H20N3O non-Born–Oppenheimer dynamics by 8.22× (6,033 qubits), and cytochrome P450 energy estimation by 2.49× (333 qubits). Attribution statistics for the three scientific applications: on average 61% of cost reductions came from within teams, 15% from the wiki, and 24% from meetings; the report notes results classically simulable (e.g., arcsin under kickmix constraints) can be numerically tested first, while large-scale or asymptotic algorithms require formal proofs.

## Practical use

Shows how to combine formal verification with multi-agent LLM search for quantum algorithm resource reduction, with a reusable spec-verify-collaborate workflow, Q·T cost benchmarks (baseline comparisons for five problems), and an anti-cheating verification pipeline. The Lean library, specs, and verified solutions are open-sourced in Google DeepMind's formal-quantum-computation repo for reproduction or extension.

## Evidence and limitations

All improvements are logical-level resource estimates; the report itself states end-to-end simulations still far exceed early fault-tolerant quantum computers, and nothing was run on real hardware. Improvements depend on the written specifications (agents cannot optimize beyond them, e.g., a fixed DFTHC decomposition excluded representation-method improvements), meeting conjectures require independent verification to count as results, cross-team attribution is hard to split precisely, and the report is dated 2026.

[Source](https://arxiv.org/pdf/2611.09822)
