# Seed Prover 1.5 Advances Formal Mathematical Proofs with an Agentic Architecture

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-24

The blog introduced Seed Prover 1.5, trained with large-scale agentic reinforcement learning to use Lean, Mathlib search, Python execution, and incremental lemma verification. Within 16.5 hours, it produced complete, compilable, and verifiable Lean proofs for the first five IMO 2025 problems, scoring 35/42 and reaching the gold-medal cutoff under previous IMO standards. Its Sketch Model converted natural-language proofs into lemma-style Lean sketches for parallel proof by the Agentic Prover, while training-set proof success rose from 50% to nearly 90% during reinforcement learning.

## Practical use

Researchers could use the technical report and public Lean code to study tool-assisted proving, sketch decomposition, and compiler-based rewards. The post also reported computational costs of approximately 0.4 GPU days per problem under pass@8*8, supporting efficiency comparisons.

## Evidence and limitations

The IMO result covered the first five problems rather than the full examination, and the medal cutoff was based on previous standards. The improvement from 50% to nearly 90% was measured on the training set and did not demonstrate the ability to solve open problems. Three-signal sketch filtering and parallel proving remained model-system evaluations; literature discovery, literature-based reasoning, and scalable formalization were future research directions.

[Source](https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture)
