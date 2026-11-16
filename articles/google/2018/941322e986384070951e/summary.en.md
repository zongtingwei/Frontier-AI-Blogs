---
article_id: 941322e986384070951e
source_content_hash: 5c534d3306ab561826e81969044f3a36a0e4a0042628ab651c65ea8986c50b25
source_summary_hash: b40c9d2d6d65c2bb4fb952c48d4eaa3b967f6343ef55e89eebc8d1be8167f52c
generated_at: '2026-11-16T15:50:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: When applied to 57 games on the Atari 2600 environment over 200 million
  frames, our algorithm achieved a new state-of-the-art performance.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 00f853317003d6ea90ab39724a0e6cbd8ba8efd625fd2b2eafb0c1a5c45b6e7d
---

# Meta-Gradient Reinforcement Learning

A DeepMind technical report by Zhongwen Xu, Hado van Hasselt, and David Silver proposes a gradient-based meta-learning method that treats the reward function (discount factor γ and bootstrapping parameter λ) as a parameterized function with tunable meta-parameters η, updated online during agent-environment interaction. The approach uses online cross-validation: an RL update on one segment of experience yields θ', whose performance on subsequent independent experience is measured by a differentiable meta-objective (MSE for prediction tasks, policy gradient objective for control), with meta-gradients computed via the chain rule and accumulated traces and applied via SGD/ADAM. To handle reward-function nonstationarity, the η embedding is fed as an extra input to the value function and policy (similar to UVFA). On Atari 2600, using IMPALA with deep ResNet over 200M frames across 57 games, meta-learning γ achieved a median human-normalized score of 267.9% on human starts (292.9% when meta-learning γ and λ), exceeding baseline IMPALA's 144.4% (γ=0.99) and Rainbow's 153%; under the no-op protocol, meta-learning γ and λ reached 287.6%. The meta-gradient updates add roughly 35% computational overhead, running at about 13k environment steps per second versus about 20k for the baseline. Ablations show removing the η embedding inputs drops the score to 183%, and demos on two Markov reward processes show the algorithm can learn per-state alternating high/low values of γ or λ.

## Practical use

Provides a complete derivation and implementation details for online meta-learning of hyperparameters (discount and bootstrapping factors) as differentiable meta-parameters, including V-trace off-policy correction, automatic differentiation, and experience reuse, useful for reducing manual tuning and improving Atari-style benchmarks in distributed actor-critic agents. The hyperparameter tables and per-game comparisons in the appendix serve as references for reproduction or method comparison.

## Evidence and limitations

Results are limited to the single-task Atari 2600 setting with per-game IMPALA experts and no population-based training; meta-hyperparameters were tuned on only six games and fixed. The Rainbow comparison differs in many respects (e.g., network depth) so gains cannot be attributed to a single factor; some games show negative returns relative to baseline (e.g., skiing, qbert, alien); the ~35% compute overhead and slower runtime are real deployment costs; the report is marked Preprint / Work in progress.

[Source](https://arxiv.org/pdf/1805.09801)
