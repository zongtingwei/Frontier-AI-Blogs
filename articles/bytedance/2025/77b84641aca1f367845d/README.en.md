# BFS-Prover: ByteDance Seed Open-Sources a Formal Theorem Proving System with 72.95% on MiniF2F

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-25

ByteDance's Doubao team proposed BFS-Prover, combining an LLM with best-first tree search (BFS) for automated formal theorem proving in Lean4, using three techniques: expert iteration with adaptive data filtering, DPO with Lean4 compiler feedback, and length normalization in BFS scoring. On the MiniF2F test set it reached 70.83% under a fixed compute budget (2048×2×600 inference calls) and 72.95% in cumulative evaluation, surpassing systems including InternLM2.5-StepProver, HunyuanProver, and DeepSeek-Prover-V1.5, and proved several IMO problems. The paper and model are open-sourced.

## Practical use

Shows how a simple BFS pipeline without MCTS or value functions can be engineered for formal proving; the paper and HuggingFace model can be used for reproduction or further research.

## Evidence and limitations

Results are official reports limited to the MiniF2F benchmark and specified compute budget; the team notes capability on undergraduate- and graduate-level theorems remains future work.

[Source](https://seed.bytedance.com/zh/blog/seed-research-%E5%BD%A2%E5%BC%8F%E5%8C%96%E6%95%B0%E5%AD%A6%E6%8E%A8%E7%90%86%E6%96%B0-sota-bfs-prover-%E6%A8%A1%E5%9E%8B%E6%9C%80%E6%96%B0%E5%BC%80%E6%BA%90)
