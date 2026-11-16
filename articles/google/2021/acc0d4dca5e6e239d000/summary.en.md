---
article_id: acc0d4dca5e6e239d000
source_content_hash: b53b380e8f2cb016feb01fcc05d0132d49ad3bfd438719efb5150da4642b4d40
source_summary_hash: 72a7b4617fee386456bfb157057ea03fc979c09910956811a9071716d7d9f575
generated_at: '2026-11-16T15:50:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieving at least 2x better final performance than baselines
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:42+00:00'
  input_hash: b3a68fcff5b911dcf85b466c41a2192f135ab9ae6f5fd2dcd2cf323d3be5ae2d
---

# ReQueST: Learning Human Objectives by Evaluating Hypothetical Behavior

This technical report proposes ReQueST (reward query synthesis via trajectory optimization), an algorithm for interactively learning a user's reward model in RL settings where the reward function and unsafe states are unknown. It trains initial-state generation and forward dynamics models from offline policy data, synthesizes hypothetical behaviors via trajectory optimization for users to label rewards, and trains a neural reward model using four acquisition functions (maximize uncertainty, maximize predicted reward to detect reward hacking, minimize predicted reward to safely explore unsafe states, maximize novelty), with a regularization constant lambda trading off query realism versus informativeness. Evaluation uses a simulated user in three domains (MNIST classification, 2D navigation, and OpenAI Gym image-based Car Racing); the report states the learned reward model transfers to new environments with different initial-state distributions and achieves at least 2x better final performance than baselines, that in 2D navigation it classifies 100% of unsafe states as unsafe and deploys an agent that avoids unsafe states versus a 75% failure rate for baseline agents, and that baseline deployed agents crash frequently while this method never actually visits unsafe states. The reward model is represented as an ensemble of state-transition classifiers (good/unsafe/neutral), with deployment using an MPC model-based RL agent.

## Practical use

Useful for learning how to actively learn reward models by synthesizing hypothetical queries with generative models: the design and combination of four acquisition functions, modeling uncertainty with classifier ensembles, tuning lambda for realism vs. informativeness, and deploying the learned reward model with MPC. The ablations (removing each acquisition function helps performance vary by domain) and lambda sweeps are directly relevant for designing active reward-learning experiments.

## Evidence and limitations

All experiments use a simulated user (auto-labeled by the true reward function), so real human users are untested. The three domains are small-scale, so extrapolation to more complex real environments is uncertain; the method depends on generative dynamics models learnable from offline data, which the report itself notes is hard in complex visual settings; directly optimizing equation (6) in Car Racing produced unintelligible queries requiring extra regularization; some setups (e.g., the artificial train/test initial-distribution shift in navigation) were deliberately constructed, making this a reference-grade research result.

[Source](https://arxiv.org/pdf/1912.05652)
