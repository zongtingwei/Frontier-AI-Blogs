---
article_id: f066aa8a1b240b40e6bc
source_content_hash: 6a656356b00a0ad1df24712782569bcc64184ee0f12d567c4c26ddcf8ef2cd3b
source_summary_hash: 83d08ac405e4b1456aa550b5896a7d002cdbd5e11f00082161ffd3aee6a13f0f
generated_at: '2026-11-16T07:28:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: generated complete, compilable, and verifiable Lean proof code for
  the first five IMO 2025 problems
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:28:40+00:00'
  input_hash: d053bc907778acc00a76050a7b558aaf3202b6f0d27e4220cf5b429b0fdbf15b
---

# Seed Prover 1.5: Advanced Mathematical Reasoning through a Novel Agentic Architecture

ByteDance's Seed team released Seed Prover 1.5, a formal math reasoning model trained with large-scale agentic RL. It converts natural-language proofs into Lean lemma sketches, and a prover agent completes formal proofs by calling tools like Mathlib retrieval, Python execution, and incremental lemma verification in parallel. The blog reports the model produced compilable Lean proofs of the first five IMO 2025 problems in 16.5 hours, scoring 35/42 under past IMO scoring criteria (gold-medal level), with the training set proof success rate rising from about 50% to nearly 90% during RL training.

## Practical use

Shows how Lean compiler feedback can serve as an objective RL reward signal, plus the concrete approach of training a sketch model with three signals (compiler verification, natural-language prover review, rubric scoring) — a useful reference for building tool-calling formal reasoning systems. The blog links a technical report (arXiv:2512.17260) and Lean proof code for Putnam 2025.

## Evidence and limitations

Performance figures are company-reported without third-party reproduction; 35/42 is a conversion under past IMO scoring criteria, not an official result. The pass@8*8 setup costs roughly 0.4 GPU-days per problem, and the future outlook section is only directional speculation.

[Source](https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture)
