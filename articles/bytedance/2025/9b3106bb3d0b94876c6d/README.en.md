# Seed Research | New SOTA in Formal Mathematical Reasoning! BFS-Prover Model Now Open Sourced

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-25

ByteDance's Doubao (Seed) team introduces BFS-Prover, an automated formal theorem-proving system combining large language models with best-first tree search. It uses three techniques: expert iteration with adaptive data filtering, direct preference optimization (DPO) based on Lean4 compiler feedback, and length-normalized scoring in BFS. On the MiniF2F test set it achieves 70.83% accuracy at a fixed budget (2048×2×600 inference calls) and 72.95% cumulative, surpassing MCTS- or value-function-based InternLM2.5-StepProver, HunyuanProver, and DeepSeek-Prover-V1.5, and proving several IMO problems. The paper is public and the model was open-sourced on HuggingFace.

## Practical use

Useful for understanding how to build a theorem-proving system without MCTS or value functions, with concrete details on data filtering, negative-feedback DPO, and length normalization. The post links to the paper (arXiv:2502.03438) and open-source model, enabling reproduction or further research in formal mathematical reasoning.

## Evidence and limitations

Results are self-reported MiniF2F evaluations of competition-level formal proofs and do not cover harder theorems; the team planned to extend to undergraduate- and graduate-level theorems but had no results at the time. Accuracy comparisons across methods depend on each method's compute budget settings.

[Source](https://seed.bytedance.com/en/blog/seed-research-new-sota-in-formal-mathematical-reasoning-bfs-prover-model-now-open-sourced)
