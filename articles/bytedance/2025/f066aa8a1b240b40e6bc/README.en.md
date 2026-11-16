# Seed Prover 1.5: Advanced Mathematical Reasoning through a Novel Agentic Architecture

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-24

ByteDance's Seed team released Seed Prover 1.5, a formal math reasoning model trained with large-scale agentic RL. It converts natural-language proofs into Lean lemma sketches, and a prover agent completes formal proofs by calling tools like Mathlib retrieval, Python execution, and incremental lemma verification in parallel. The blog reports the model produced compilable Lean proofs of the first five IMO 2025 problems in 16.5 hours, scoring 35/42 under past IMO scoring criteria (gold-medal level), with the training set proof success rate rising from about 50% to nearly 90% during RL training.

## Practical use

Shows how Lean compiler feedback can serve as an objective RL reward signal, plus the concrete approach of training a sketch model with three signals (compiler verification, natural-language prover review, rubric scoring) — a useful reference for building tool-calling formal reasoning systems. The blog links a technical report (arXiv:2512.17260) and Lean proof code for Putnam 2025.

## Evidence and limitations

Performance figures are company-reported without third-party reproduction; 35/42 is a conversion under past IMO scoring criteria, not an official result. The pass@8*8 setup costs roughly 0.4 GPU-days per problem, and the future outlook section is only directional speculation.

[Source](https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture)
