---
article_id: 77b84641aca1f367845d
source_content_hash: 2fe87194462040e99e99cb801283eb6391afb8bcea9742b13c8017173f01eca8
source_summary_hash: 0a81718685c0c3afcbaba72152383fcae792a61b5ce2acb00f178a61a41fb1e1
generated_at: '2026-11-16T12:54:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 在数学定理证明基准 MiniF2F 测试集上，BFS-Prover 取得了 72.95% 准确率，超越此前所有方法。
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:54:30+00:00'
  input_hash: ee409b1f9a4b60484006315cd26d625e1a3a3934c5a16973a191ba51ce2566bf
---

# BFS-Prover: ByteDance Seed Open-Sources a Formal Theorem Proving System with 72.95% on MiniF2F

ByteDance's Doubao team proposed BFS-Prover, combining an LLM with best-first tree search (BFS) for automated formal theorem proving in Lean4, using three techniques: expert iteration with adaptive data filtering, DPO with Lean4 compiler feedback, and length normalization in BFS scoring. On the MiniF2F test set it reached 70.83% under a fixed compute budget (2048×2×600 inference calls) and 72.95% in cumulative evaluation, surpassing systems including InternLM2.5-StepProver, HunyuanProver, and DeepSeek-Prover-V1.5, and proved several IMO problems. The paper and model are open-sourced.

## Practical use

Shows how a simple BFS pipeline without MCTS or value functions can be engineered for formal proving; the paper and HuggingFace model can be used for reproduction or further research.

## Evidence and limitations

Results are official reports limited to the MiniF2F benchmark and specified compute budget; the team notes capability on undergraduate- and graduate-level theorems remains future work.

[Source](https://seed.bytedance.com/zh/blog/seed-research-%E5%BD%A2%E5%BC%8F%E5%8C%96%E6%95%B0%E5%AD%A6%E6%8E%A8%E7%90%86%E6%96%B0-sota-bfs-prover-%E6%A8%A1%E5%9E%8B%E6%9C%80%E6%96%B0%E5%BC%80%E6%BA%90)
