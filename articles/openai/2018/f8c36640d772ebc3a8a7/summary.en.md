---
article_id: f8c36640d772ebc3a8a7
source_content_hash: 7727ef04fc46d0430b390b9d2b84f2cc285394c21f223037934ad7d268bc424c
source_summary_hash: 4e4a9982255a611927a22e7a7baeff8a1f9acdc75bbb70699d1d1523178bdefd
generated_at: '2026-11-13T10:51:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we derive a bias-free action-dependent baseline for variance reduction
  which fully exploits the structural form
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 3556d8e252bd2d2f32d585d5e51a514df4de624c87f5b3b0f80d5ff2f9694e2b
---

# Variance reduction for policy gradient with action-dependent factorized baselines

Addressing the high variance of policy gradient estimates in long-horizon or high-dimensional action spaces, this work proposes action-dependent baselines exploiting the structure of the stochastic policy, remaining unbiased without extra assumptions on the MDP. Through theoretical analysis and numerical experiments, the authors report faster learning on standard benchmarks, hand manipulation, and synthetic tasks, including a 2000-dimensional target-matching task beyond the 2D and 1000-dimensional cases. The approach can extend to partially observable and multi-agent tasks.

## Practical use

A reference for designing gradient estimators in high-dimensional control, focusing on using policy factorization structure to add baseline information while controlling estimator bias.

## Evidence and limitations

The page provides only an abstract, without formulas, specific policy decomposition conditions, control data, or magnitudes of speedup. The 2000-dimensional result comes from a synthetic task and should not be treated as real-robot validation.

[Source](https://openai.com/index/variance-reduction-for-policy-gradient-with-action-dependent-factorized-baselines)
