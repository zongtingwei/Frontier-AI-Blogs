---
article_id: d28578dd519f750a7cc6
source_content_hash: 9b42b06b5e189215fef6e0a26e6120d0b3430875524800ae9bceb7f21f4a3218
source_summary_hash: 80496bf93d2ed7dc84c879ab683761e111e37a2069f8dee0b09d9b15a98a2e66
generated_at: '2026-11-19T05:33:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: FeUdal Networks for Hierarchical Reinforcement Learning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:18+00:00'
  input_hash: 7d43a811cba14201f67bf9907bcebfc2cae54e5e832a3e63d7c0b3363d8e0ed5
---

# FeUdal Networks for Hierarchical Reinforcement Learning

This report introduces FeUdal Networks (FuN), a two-level hierarchical RL architecture inspired by Dayan & Hinton (1993): a Manager sets directional goals in latent space at a low temporal resolution, while a Worker produces raw actions each environment step and is motivated by intrinsic rewards to follow those goals; no gradients flow between Manager and Worker, and the Manager is trained independently on environmental reward using an approximate transition policy gradient and a novel dilated LSTM (r=10, prediction horizon c=10). Using A3C optimization, experiments on ATARI games and DeepMind Lab 3D memory tasks against CNN+LSTM baselines show FuN solving Montezuma's Revenge's first room in under 200 epochs and reaching up to 2600 points, versus the LSTM baseline needing over 300 epochs to reach 400 and stalling until ~900 epochs; FuN substantially outperforms baselines on Ms. Pacman, Amidar, and Gravitar, and against Option-Critic it roughly matches Seaquest, doubles Ms. Pacman, exceeds Zaxxon by more than 3x, and exceeds Asterix by more than 20x; on water maze, T-maze, and non-match memory tasks FuN is consistently faster and better than LSTM. Ablations confirm the transition policy gradient, directional (rather than absolute) goals, the Manager's low temporal resolution, and intrinsic rewards as key designs.

## Practical use

Useful for understanding the decoupling of goal-setting from goal-reaching in hierarchical RL, the math of directional latent goals and transition policy gradients, and how dilated LSTM enables long-sequence BPTT (400 for FuN vs. 100, which hurts performance). The ablations and hyperparameter details (learning rate, discount, BPTT length) aid reproduction or design of similar hierarchical agents, and transfer experiments show the Manager's transition policy transfers across action repeat settings.

## Evidence and limitations

Results cover only a subset of ATARI games and 4 DeepMind Lab memory tasks, not full benchmarks; on Seaquest, Breakout, and Alien the LSTM baseline matches or beats FuN, which the report attributes to long-term credit assignment not being critical there. The Option-Critic comparison uses scores reported in the original paper rather than unified reruns, the dLSTM alone typically underperforms LSTM and full FuN, and generalization beyond the A3C-era setup was not systematically tested.

[Source](https://arxiv.org/pdf/1703.01161)
