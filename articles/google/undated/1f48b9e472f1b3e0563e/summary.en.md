---
article_id: 1f48b9e472f1b3e0563e
source_content_hash: 146190333b5dbc7226ac0d37315ebf7b822db0bba07a7f334b8e516cb1bdc88c
source_summary_hash: 946770bb0645d6b78767379aca1f2aaffd135d3b82fd50f3be096a9bad659979
generated_at: '2026-11-16T15:52:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: replacing the conventional exploration heuristics for A3C, DQN and
  Dueling agents
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: ce35cc398e5c5c4354309c837406c2db9fe531c4dfe853ae30e6a31aafa8a46f
---

# Noisy Networks for Exploration

The paper proposes NoisyNet, which parameterizes linear-layer weights and biases as μ + σε, with the noise variance σ as a learnable parameter optimized jointly with the rest of the network via the reinforcement learning loss, replacing hand-tuned exploration heuristics (ε-greedy, entropy bonuses) with learned parameter-space noise. It supports independent and factorized Gaussians: DQN/Dueling use factorized noise with parameters resampled after each optimization step, while A3C uses independent noise held fixed over the roll-out for on-policy consistency, with the entropy bonus removed. On 57 Atari games, median human-normalized scores improved versus baselines: NoisyNet-DQN by 48% (83→123), NoisyNet-Dueling by 30% (132→172), and NoisyNet-A3C by 18% (80→94), with some games (e.g., Beam rider, Asteroids, Freeway) rising from below-human to above-human performance at small computational cost. Analysis shows noise parameters in the last layer decrease during training but not necessarily in the penultimate layer, suggesting NoisyNet learns problem-specific exploration strategies rather than a fixed schedule.

## Practical use

Useful for understanding parameter-space noise as an exploration mechanism in deep RL, including the noisy linear layer formula, trade-offs between the two noise distributions, initialization settings (σ=0.017; factorized σ0=0.5), and concrete modifications for DQN, Dueling, and A3C. Complete pseudocode is provided, making it easy to replace ε-greedy or entropy bonuses in existing deep RL algorithms.

## Evidence and limitations

Results are limited to 57 Atari games with 3 seeds per configuration and are not validated in other environments. The gains may partly come from effects of the modified loss on optimization, and the exploration versus optimization effects are not rigorously separated; suggested extensions to DDPG, TRPO, C51, and LSTMs are only outlook, with no experimental evidence.

[Source](https://arxiv.org/pdf/1706.10295)
