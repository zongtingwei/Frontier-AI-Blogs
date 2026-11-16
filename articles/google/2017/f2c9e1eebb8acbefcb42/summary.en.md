---
article_id: f2c9e1eebb8acbefcb42
source_content_hash: 0773f10b03bf69fc773fd5f2dcbbb4e6cd2449a676e132b5d972e3cb1fd853cd
source_summary_hash: 2213b6e95142416619d981ffa59e3695727068d60f8433579b516cc12d52d766
generated_at: '2026-11-16T15:51:00+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: C51 has outperformed a fully trained DQN agent
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: bcb6b1cd7320690a1950409c76793b9c99b7b16a1d7a7f6ed81e02aa493a3781
---

# A Distributional Perspective on Reinforcement Learning: Categorical DQN (C51) Technical Report

The report proposes modeling the full distribution of stochastic returns Z (the value distribution) rather than its expectation Q as the central object of reinforcement learning, deriving a distributional Bellman equation and proving that the distributional Bellman operator for a fixed policy is a γ-contraction under the maximal-form Wasserstein metric d̄p, but not under total variation, KL divergence, or Kolmogorov distance; in the control setting the optimality operator is not a contraction under any distribution metric and only converges weakly to the set of stationary optimal value distributions. Algorithmically, the value distribution is parameterized by N atoms on a fixed support bounded by VMIN and VMAX (VMAX=-VMIN=10, N=51), and a categorical algorithm projects sampled Bellman updates onto the atom support, trained with a cross-entropy (KL) loss, forming Categorical DQN (C51). Evaluated on 57 Atari 2600 games in the Arcade Learning Environment (DQN architecture, Adam optimizer, roughly 200 million training frames), C51 beats DQN, Double DQN, Dueling, and Prioritized Replay baselines on most games: after erratum, mean/median human-normalized scores of 701%/178%, exceeding human baseline on over 40 games; at 50 million frames it surpasses a fully trained DQN in 45/57 games; under stochastic execution (p=0.25 action rejection) mean/median improve by 126%/21.5%. The report also uses 10,000 Monte-Carlo trajectories on CliffWalk to verify the categorical projection minimizes Wasserstein distance, whereas directly minimizing a Wasserstein loss by SGD gets stuck in local optima.

## Practical use

Serves as a foundational theoretical and algorithmic reference for distributional RL: understanding the convergence boundaries of the distributional Bellman operator (contraction for policy evaluation, non-contraction in control) and the concrete implementation of the categorical projected update (Algorithm 1). Its per-game Atari score table (Figure 14) can be used to benchmark later algorithms, and the discussion of why learning distributions helps (sparse rewards, state aliasing, inherent randomness) can inform algorithm design.

## Evidence and limitations

Theory and experiments are limited to discrete-action, discounted-return MDPs and the Atari/ALE benchmark, with no validation on continuous control or other domains; convergence in the control setting is only weak/pointwise to the set of stationary optimal value distributions, and Atari scores reflect evaluations at the time of the report, with UNREAL noted by the authors as not fully comparable due to asynchronous settings and per-game tuning. An erratum corrected the mean score from a misreported 1010% to 701% (due to Atlantis exceeding the 30-minute evaluation cap; capped at 30 minutes it scores 841,075), and no replication or downstream-application evidence beyond Atari is provided.

[Source](https://arxiv.org/pdf/1707.06887)
