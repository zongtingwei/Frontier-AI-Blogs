---
article_id: 0e9fb0eb84f13acffdc5
source_content_hash: 96989ed54113c27953edaea9d694c4562dea43493f581ac14dc7abfdac43393c
source_summary_hash: 5149a6c0fd34c0028beba9ddf333a02dfdb501d66522e46f49df6be460cf5d7a
generated_at: '2026-11-16T07:19:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a novel agentic framework for formal verification at unprecedented
  depth
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T07:20:33+00:00'
  input_hash: 86cba981fc4e1eb9000416d3782470e6cb1cc9182ed09f02181b6972c48bd139
---

# Introducing AlphaProof Code: a breakthrough in verifying complex software at depth

Google DeepMind's AlphaProof Code is a multi-LLM agentic framework combining human experts and AI for formal verification. Experts and models collaboratively translate Signal's security goals into mathematical specifications reviewed item by item; agents powered by Gemini Carbon generate over six million lines of Lean proof code, which Lean mechanically checks, with humans reviewing only about 1% of flagged regions. The company reports the verification took four weeks, is the first implementation-level formal verification of a widely deployed cryptographic protocol, and validated the system by reinjecting two known real vulnerabilities into an isolated version to confirm it can prove vulnerable code insecure.

## Practical use

Shows how AI agents can compile a production-grade cryptographic protocol implementation into Lean theorems and automatically prove security properties, including the concrete division of labor for specification, proof generation, and compressing human review to about 1%. Open verification artifacts and a technical paper allow reuse of the method.

## Evidence and limitations

Results are company-reported and specific to Signal's particular code and pre-set security properties; the vulnerability tests covered only two known, already-fixed vulnerabilities in an isolated environment. Extension to medical device firmware, grid software, and other systems remains future work and is unproven.

[Source](https://deepmind.google/blog/introducing-alphaproof-code)
