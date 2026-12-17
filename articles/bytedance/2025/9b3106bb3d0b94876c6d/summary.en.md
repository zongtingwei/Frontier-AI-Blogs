---
article_id: 9b3106bb3d0b94876c6d
source_content_hash: e3e33cbcc493fb568be3d7417c508060753d92623b794407ab042d7eaacaa27b
source_summary_hash: 2aedce64fd3e21afc3606c38971190313e759b0cb989dfa1aaed3f95c5d07c79
generated_at: '2026-12-16T12:54:18+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The team found that the simple BFS method, after systematic optimization,
  can deliver superior performance and efficiency
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:18+00:00'
  input_hash: 1089e22e73a956a0f4547b38c10d5538c59a19611bd340b00855305edacfd522
---

# BFS-Prover Achieves New Formal-Proving Results with Simplified Search

BFS-Prover combines an LLM with best-first tree search, using expert iteration with adaptive filtering, DPO based on Lean4 error feedback, and length normalization, without relying on MCTS or value functions. LeanDojo connects data generation, training, and search in a closed loop. It reached 70.83% accuracy on MiniF2F under a fixed budget and 72.95% in cumulative evaluation, surpassing the systems compared in the article; it also proved five IMO problems in the test set, with the model and paper publicly released at publication.

## Practical use

It provides a relatively simple search baseline for automated theorem proving and shows how compiler negative feedback can become preference data and how path scoring can balance exploitation of likely paths with deeper exploration.

## Evidence and limitations

Results are limited to MiniF2F, the specified search budgets, and the cumulative evaluation protocol, and cannot be extrapolated to undergraduate, graduate, or open mathematical problems. The reported SOTA is relative to the listed systems and is not evidence of general mathematical ability.

[Source](https://seed.bytedance.com/en/blog/seed-research-new-sota-in-formal-mathematical-reasoning-bfs-prover-model-now-open-sourced)
