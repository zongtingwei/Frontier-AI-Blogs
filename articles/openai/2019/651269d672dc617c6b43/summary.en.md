---
article_id: 651269d672dc617c6b43
source_content_hash: 90f9c0a9fdf1f9bfbd454a1aadfd6c13269acb770dd7de04331fb7589f110ca1
source_summary_hash: 76a37eaab69aa2e3f09c45299effb571c56398c404f7cfb56f9ead24520d5ed9
generated_at: '2026-11-13T15:53:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the agent learns the value function with fewer interactions
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: e0f2ef8a4c70acb9b18950680f1100d8f1c43339faf1385c7ec8f02be1143662
---

# POLO: Combining Online Planning, Offline Value Learning, and Exploration for Control

Assuming an accurate internal dynamics model, POLO combines online model predictive control, offline value-function learning, and uncertainty-driven exploration: value estimates provide terminal planning rewards, multistep trajectory optimization generates learning targets from replay-buffer states, and value-network ensembles with randomized priors and optimistic aggregation guide temporally coherent exploration. The theoretical analysis shows that, under the relevant optimization conditions, multistep planning can reduce the effects of value-approximation errors and multistep Bellman updates can accelerate information propagation; in experiments, 32-step planning covers more of a reward-free two-dimensional environment than stepwise random exploration or one-step decisions, while learned terminal values outperform pure controllers with the same planning horizon on humanoid get-up and in-hand object reorientation tasks, and longer target-generation horizons reduce required environment interactions. The reported humanoid task uses 12,000 simulation steps, equivalent to 96 seconds of environment experience, but requires 24 CPU-core hours of computation, supporting improved control-learning efficiency with an accurate known model without demonstrating physical-robot learning in 96 seconds of wall-clock time or resolving dynamics-model mismatch.

## Practical use

POLO offers a continuous-control research baseline for settings with reliable simulation models, allowing separate tests of terminal values, planning horizons, multistep learning targets, and ensemble-based exploration. It also helps distinguish environment sample efficiency from actual computational cost.

## Evidence and limitations

The main evidence comes from simulation with accurate internal dynamics and cannot be directly extended to physical robots or settings with unknown models. The theoretical bounds depend on the relevant planning-optimization conditions and, for general stochastic systems, require optimization over feedback policies; local numerical solutions do not automatically satisfy these bounds, and resource comparisons with model-free methods involve different assumptions.

[Source](https://arxiv.org/pdf/1811.01848)
