---
article_id: dc0f09fcd81792aca048
source_content_hash: ccc01847b73bcbe78129ea9067d97e0edb9b8b817e3cd4df83931f5064095587
source_summary_hash: fd80296b4fc86330a1df132c8ec8f4a6b6e713beb31fb0bc0df2b6365b86a0a8
generated_at: '2026-12-13T13:06:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: An alternative is to add noise directly to the agent's parameters
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:07:04+00:00'
  input_hash: b1b01302ecca80e7932f3f2494e9e4e114445bb3c9d4676563f562ef1ba6396d
---

# Parameter Space Noise for Exploration

This ICLR 2018 technical report proposes replacing traditional action-space noise with parameter-space noise for exploration in reinforcement learning: at the start of each episode, Gaussian perturbation is added to the policy network parameters (θ̃ = θ + N(0, σ²I)), and the perturbed policy stays fixed throughout the rollout, so the same state produces consistent actions, yielding state-dependent structured exploration. To make perturbations effective in deep networks, the report adds layer normalization between perturbed layers and proposes adaptive noise scaling that adjusts σ based on the distance in action space between perturbed and unperturbed policies (KL divergence for DQN, mean squared action-space distance for DDPG, trust-region constraint for TRPO). Experiments on 21 Atari games in the ALE (DQN, 40 million frames) and continuous-control tasks in OpenAI Gym (DDPG, TRPO) show parameter noise often outperforms ε-greedy and Gaussian action noise, especially in games requiring consistent behavior (Enduro, Freeway) and sparse-reward environments (in SparseCartpoleSwingup and SparseMountainCar only parameter noise learned successful policies); compared with evolution strategies (ES), DQN with parameter noise beat ES trained for 1 billion frames in 15 of 21 games using only 40 million frames.

## Practical use

It offers a simple-to-implement exploration alternative for deep RL that combines directly with off-the-shelf algorithms such as DQN, DDPG, and TRPO; the report provides distance metrics, adaptive scaling formulas, and full hyperparameters for each algorithm, with an open-source reference implementation, useful for improving exploration in sparse-reward or consistency-demanding tasks.

## Evidence and limitations

Parameter noise does not guarantee better exploration: on very hard-to-explore games (e.g., Montezuma's Revenge) parameter-noise DQN scores 0, and although it beat ES in 15/21 games, it performed worse on games like Gravitar, Solaris, and WizardOfWor; the report also notes parameter noise may work poorly when the optimal action must change with state, so per-task evaluation is needed. All results come from ALE and Gym/rllab simulated environments, with no real-robot or clinical settings.

[Source](https://arxiv.org/pdf/1706.01905)
