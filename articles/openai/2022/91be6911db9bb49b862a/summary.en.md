---
article_id: 91be6911db9bb49b862a
source_content_hash: 31505c6d456e9cd7496bdd92f788a896bbd3e77516ea76c78726ee194d5a80c2
source_summary_hash: 844b485de8db057bded38f2bde53dd1c54f97a8f56d48521cdbafb26f80a72ce
generated_at: '2026-12-09T01:19:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Stanislas Polu 1 Jesse Michael Han 1 Kunhao Zheng 2 Mantas Baksys 3
  Igor Babuschkin 1 Ilya Sutskever 1
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T01:19:53+00:00'
  input_hash: f626e2dab3899affe8c92900ff351c078c4e9556826a5ffd0bcd9e347db102f8
---

# Formal Mathematics Statement Curriculum Learning: Expert Iteration with GPT-f in Lean

The report (arXiv:2202.01344) applies expert iteration (alternating proof search and training) to the GPT-f language model in the Lean theorem proving environment and introduces the lean-gym REPL interface to parallelize proof search. The 774M-parameter decoder-only Transformer is pretrained on GPT-3-processed CommonCrawl (300B tokens) and an updated WebMath corpus (72B tokens), then fine-tuned on tactic and mix1 datasets extracted from mathlib, using the proofstep objective and a new proofsize objective (estimating proof length with 11 buckets) to guide best-first search. After 8 iterations on mathlib-train, mathlib-valid pass@1 rose from 56.3% to 62.6%; on 5600 statements from a synthetic inequality generator (difficulty controlled by combinational depth ND and expression complexity NS), expert iteration solved problems of difficulty ND=6 without gold proofs, while sampling-only search solved 0 at that difficulty. The authors also hand-formalized 327 exercises (miniF2F-curriculum) and, combined with synth-ineq for curriculum learning, achieved 47.3% pass@64 (a=64) on miniF2F-valid and 36.6% on miniF2F-test, at the time exceeding the prior best of Zheng et al. 2021 (23.9%/24.6%), and over 75% pass@64 on mathlib.

## Practical use

Provides methodological details of expert iteration and statement curriculum learning for formal theorem proving, including the proofsize value function design, data deduplication and virtual proof tree construction, lean-gym implementation, and an experimental paradigm using difficulty-controllable synthetic statements to validate curriculum learning—reusable in automated reasoning research design.

## Evidence and limitations

Results are limited to the Lean/mathlib environment of the time and a 774M model; training the θ9full run required roughly 2000 A100-days. The authors state the model struggles to chain more than 2–3 steps of nontrivial reasoning and generates shallow cuts, far from reliably solving Olympiad-level problems; some IMO-adapted problems were formalized as weakened versions; only 100/327 statements in miniF2F-curriculum were solved, indicating insufficient curriculum density; and scaling laws for model size were not systematically studied.

[Source](https://arxiv.org/pdf/2202.01344)
