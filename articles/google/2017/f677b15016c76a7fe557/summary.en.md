---
article_id: f677b15016c76a7fe557
source_content_hash: 17338b53b6eb5472d819076f3694407fa351e33b84c113f417979c9db526b2fd
source_summary_hash: 8f777eee8b2aeb1437cbd7ca6464b267fdd4eec1539d9a03c671ef4a2d2dc2c2
generated_at: '2026-11-16T15:51:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we bound (Pbkπk −P πk )Vh+1∗ instead (for which a bound with no dependence
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 4e358cf71f425088e1aaafc74cf2c18d9c0ead0efdcdd8d917eb0dc461eb4571
---

# Minimax Regret Bounds for Reinforcement Learning: Theoretical Analysis of the UCBVI Algorithm

This report examines provably optimal exploration in finite-horizon MDPs, presenting the UCBVI algorithm based on optimistic value iteration (DeepMind; authors Azar, Osband, Munos, July 2017). It has two variants: UCBVI-CH, using simple exploration bonuses from the Chernoff-Hoeffding inequality, and UCBVI-BF, using Bernstein-Freedman inequality with empirical variances of the next-state value function to build bonuses. High-probability regret bounds are Õ(H^{3/2}√(SAK)+H²S²AL²) for UCBVI-CH and Õ(30HL√(SAK)+2500H²S²AL²+4H^{3/2}√(KL)) for UCBVI-BF; when T≥H³S³A and SA≥H, UCBVI-BF achieves Õ(√(HSAT)), matching the established Ω(√(HSAT)) lower bound up to log factors. Two key analysis tricks: applying concentration inequalities directly to the optimal value function (rather than building confidence sets over transition probabilities, reducing S dependence to √S), and a recursive Bellman-type law of total variance showing the sum of exploration bonuses grows as √H rather than linearly in H.

## Practical use

Useful for understanding derivation techniques for tabular RL regret bounds, especially improving dependence on state count by concentrating on value functions rather than transition probabilities, and the design of variance-aware exploration bonuses. Theoretical researchers can use its proof structure (bootstrapping regret bounds to show the value function is a UCB) as a template for designing near-optimal exploration algorithms.

## Evidence and limitations

The analysis covers only episodic finite-horizon MDPs, not more general weakly communicating settings, and assumes the horizon H is known to the learner. The regret bound only improves on prior results when T≥H³S³A, whether the lower bound can be matched for small T remains open; the authors note the higher-order Õ(H²S²A) and H√T terms may be improvable with finer analysis; rewards are assumed deterministic, in [0,1], and known (unknown stochastic rewards is called not hard but out of scope); all results are high-probability theoretical guarantees with no empirical validation.

[Source](https://arxiv.org/pdf/1703.05449)
