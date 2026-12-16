---
article_id: 929cfec874d5162d13bc
source_content_hash: 4bc6454bbe52cd20361354e0f54851094ce4855fd7fe608b39102fcb654f3acb
source_summary_hash: 583404d2a19427682c0270d1cb856d87c96330cbf524e345aba0514cbaf686b1
generated_at: '2026-12-16T04:24:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: BFS-Prover achieves a state-of-the-art score of 72.95% on the MiniF2F
  test set
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:25:58+00:00'
  input_hash: dc747c9579090133da1b049b4b859d207baee53e78d2c651f1b45b56c737897c
---

# BFS-Prover: Scalable Best-First Tree Search for LLM-based Automatic Theorem Proving

BFS-Prover is a Lean4 automatic theorem proving system based on best-first tree search, challenging the assumption that ATP requires MCTS and value functions. It introduces three innovations: strategic data filtering in expert iteration using width-32 beam search to exclude easy theorems solvable by the current policy; using Lean compiler errors to construct positive and negative state-policy pairs for DPO refinement of a 7B policy model based on Qwen2.5-Math-7B; and length normalization in the BFS score (score divided by L^α with tunable α) to counter bias against long proofs. The training corpus has roughly 900,000 proof-free formalized statements from NuminaMath-CoT auto-formalization, Mathlib, and Lean-Workbook. Using Ray-based distributed search (8 A100 80GB GPUs and 96 concurrent prover instances per machine), it scores 70.83%±0.89% on MiniF2F at a fixed budget (2048×2×600), and 72.95% with accumulated search over multiple hyperparameter configurations, surpassing DeepSeek-Prover-V1.5 (63.5%), InternLM2.5-StepProver (65.9%), and HunyuanProver (68.4%) without a critic model. Scaling experiments show logarithmic improvement with search passes for both SFT (64.58% at pass@64 to 70.38% at pass@2048) and SFT+DPO (64.98% to 70.83%), with DPO consistently outperforming SFT; average proof length rose from 10.2 to 16.7 tactics during expert iteration without policy token length distribution collapse. The model is open-sourced at ByteDance-Seed/BFS-Prover-V1-7B on Hugging Face.

## Practical use

Offers a lightweight alternative to MCTS and value functions for LLM theorem proving, with a complete training pipeline (expert iteration, DPO negative-signal use, length-normalized search). The 72.95% MiniF2F cumulative result and logarithmic scaling pattern serve as baselines for comparing new methods, and the open 7B model plus Ray-based distributed architecture support reproduction and large-scale parallel search engineering.

## Evidence and limitations

Results are limited to Lean 4.7.0 and MiniF2F competition-level problems and do not indicate broader mathematical proof capability. The authors note the 7B policy model may limit learning of complex reasoning patterns (larger 32B/70B models pose GPU memory, latency, and context challenges), and logarithmic scaling with diminishing returns suggests a ceiling on pure search scaling; the IMO problems in the appendix are showcase examples, with MiniF2F numbers as the authoritative evaluation.

[Source](https://arxiv.org/pdf/2502.03438)
