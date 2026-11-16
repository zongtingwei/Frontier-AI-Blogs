---
article_id: 9b3106bb3d0b94876c6d
source_content_hash: 7fe66487eba8166ea0da9fc17ec00b78380ca809c95316305efc5534265676c2
source_summary_hash: 779d5071624e07c8359c14072cbc4d6187bf2f25574f54272c18d1ff957d8338
generated_at: '2026-11-16T08:45:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: BFS-Prover achieved a 72.95% accuracy on the benchmark MiniF2F test
  set
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:49:02+00:00'
  input_hash: 17096c331b3c1ae7e9f8350a69b15c520212957a92e6eee8d4a362f940286faf
---

# Seed Research | New SOTA in Formal Mathematical Reasoning! BFS-Prover Model Now Open Sourced

ByteDance's Doubao (Seed) team introduces BFS-Prover, an automated formal theorem-proving system combining large language models with best-first tree search. It uses three techniques: expert iteration with adaptive data filtering, direct preference optimization (DPO) based on Lean4 compiler feedback, and length-normalized scoring in BFS. On the MiniF2F test set it achieves 70.83% accuracy at a fixed budget (2048×2×600 inference calls) and 72.95% cumulative, surpassing MCTS- or value-function-based InternLM2.5-StepProver, HunyuanProver, and DeepSeek-Prover-V1.5, and proving several IMO problems. The paper is public and the model was open-sourced on HuggingFace.

## Practical use

Useful for understanding how to build a theorem-proving system without MCTS or value functions, with concrete details on data filtering, negative-feedback DPO, and length normalization. The post links to the paper (arXiv:2502.03438) and open-source model, enabling reproduction or further research in formal mathematical reasoning.

## Evidence and limitations

Results are self-reported MiniF2F evaluations of competition-level formal proofs and do not cover harder theorems; the team planned to extend to undergraduate- and graduate-level theorems but had no results at the time. Accuracy comparisons across methods depend on each method's compute budget settings.

[Source](https://seed.bytedance.com/en/blog/seed-research-new-sota-in-formal-mathematical-reasoning-bfs-prover-model-now-open-sourced)
