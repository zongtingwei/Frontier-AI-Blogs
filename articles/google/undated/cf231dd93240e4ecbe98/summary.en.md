---
article_id: cf231dd93240e4ecbe98
source_content_hash: 091a4af8ecd0316682f8e8cf7e77b2e08059dbf8ecfb69c635aa1dd20697056d
source_summary_hash: 31f9e7c9ea881c3c82d98d0b79c91abacf32f45734c3526116c783204e3f3a8a
generated_at: '2026-11-16T15:51:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the sample complexity of TrailBlazer improves over previous worst-case
  guarantees
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 6c98fcfaba4b997055770ceae0fcfc76bccc2375625ca062714725c2fe338228
---

# TrailBlazer: Sample-Efficient Monte-Carlo Planning (NIPS 2016)

The report proposes TrailBlazer, a Monte-Carlo planning algorithm for MDPs with a generative model, handling both finite and infinite numbers of next states N. It uses a planning tree with alternating MAX (action maximization) and AVG (state expectation) nodes, splitting each query request into a bias-controlling parameter ε and a variance-controlling parameter m, unlike prior optimistic methods that rely on a single confidence interval. MAX nodes prune suboptimal actions via upper and lower bounds, while AVG nodes, once an action is fixed, keep only the top m samples and discard extra nodes sampled to identify the action, avoiding over-refined paths. Theoretical results include PAC consistency (Theorem 1) and two problem-dependent sample complexity bounds: for finite N, (1/ε)^max(2, log(Nκ)/log(1/γ)), improving on the worst-case bound of Szörényi et al.'s StOP, where κ characterizes the branching factor of the near-optimal node set; for infinite N with finite difficulty measure d, the expected complexity is (1/ε)^(2+d), reaching the Monte-Carlo order of 1/ε² when the action gap along near-optimal paths is non-vanishing (d=0). The algorithm naturally supports anytime running, is simple to implement, and is numerically efficient.

## Practical use

Useful for understanding structure-adaptive tree-search planning when a generative model is available; its bias-variance-separated query design, the definitions of the near-optimal node set (κ, d), and the trick of discarding extra samples to control sample count are directly relevant to designing or analyzing MCTS-style algorithms and theoretical sample complexity bounds.

## Evidence and limitations

All conclusions are theoretical analyses and guarantees from the NIPS 2016 report, which includes no numerical experiments on specific environments for comparison. The infinite-N complexity bound holds in expectation rather than with high probability, and κ and d are problem-dependent quantities that are typically hard to compute directly in practice.

[Source](https://proceedings.neurips.cc/paper_files/paper/2016/file/7b4773c039d539af17c883eb9283dd14-Paper.pdf)
