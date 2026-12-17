---
article_id: f066aa8a1b240b40e6bc
source_content_hash: f8a38b79ce932cae5e903f7fd20b4501609e3f68a70fbbfb76c27fd04b5eb555
source_summary_hash: cc0a69852c0edf4ac1c9ad440c7c13e1716081742a5eb0620e98ab34e8a620fe
generated_at: '2026-12-16T12:54:33+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Through large-scale Agentic Reinforcement Learning (RL) training, its
  reasoning capability and efficiency have advanced significantly
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:33+00:00'
  input_hash: 7551c8736b89b945b8b7ec111a00cbab7d354e46f4b045960d75d4202b2e3868
---

# Seed Prover 1.5 Advances Formal Mathematical Proofs with an Agentic Architecture

The blog introduced Seed Prover 1.5, trained with large-scale agentic reinforcement learning to use Lean, Mathlib search, Python execution, and incremental lemma verification. Within 16.5 hours, it produced complete, compilable, and verifiable Lean proofs for the first five IMO 2025 problems, scoring 35/42 and reaching the gold-medal cutoff under previous IMO standards. Its Sketch Model converted natural-language proofs into lemma-style Lean sketches for parallel proof by the Agentic Prover, while training-set proof success rose from 50% to nearly 90% during reinforcement learning.

## Practical use

Researchers could use the technical report and public Lean code to study tool-assisted proving, sketch decomposition, and compiler-based rewards. The post also reported computational costs of approximately 0.4 GPU days per problem under pass@8*8, supporting efficiency comparisons.

## Evidence and limitations

The IMO result covered the first five problems rather than the full examination, and the medal cutoff was based on previous standards. The improvement from 50% to nearly 90% was measured on the training set and did not demonstrate the ability to solve open problems. Three-signal sketch filtering and parallel proving remained model-system evaluations; literature discovery, literature-based reasoning, and scalable formalization were future research directions.

[Source](https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture)
