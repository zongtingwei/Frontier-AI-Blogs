---
article_id: f71e1806c870cadc3c1a
source_content_hash: 138b903cafd300361bc9f6436fc875ae7da270d990ca0e26013768f24e435abb
source_summary_hash: 5c622b18e9f1e673614cf05491efafc132c25dbc8fa4c531ab503f65a0f8b52e
generated_at: '2026-11-16T15:51:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reaching a performance of 85% of levels solved vs. a maximum of under
  60%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:41+00:00'
  input_hash: 7951cbf0c4aa694b50fd294fbbd118df38ed2507b01850b6f9b1ef7de9956e6a
---

# Imagination-Augmented Agents for Deep Reinforcement Learning

This report proposes Imagination-Augmented Agents (I2A), a hybrid model-free/model-based RL architecture: a learned environment model rolls out imagined trajectories (one per candidate action), an LSTM rollout encoder interprets them as a whole, and the encoding is combined with a model-free path in the policy network, learned end-to-end to exploit imperfect model predictions rather than relying on classical planning. The rollout policy is obtained by distilling the I2A policy, and the agent is trained with A3C. On procedurally generated Sokoban, I2A (rollout length 5) solves about 85% of levels versus under 60% for the standard model-free baseline and about 70% for a capacity-matched baseline; accounting for environment-model pretraining (under 1e8 frames), I2A surpasses the baseline after roughly 3e8 total frames. Rollout length 15 exceeds 90% with diminishing returns. With a low-quality model containing severe artifacts, I2A performance stays similar, while a Monte Carlo search baseline without a rollout encoder degrades catastrophically. To reach 87% of levels, I2A needs about 1400 model calls on average versus about 25000 for MCTS. An I2A trained on 4 boxes still solves over half of 7-box levels. On MiniPacman's five tasks sharing environment dynamics, a single environment model is reused across all tasks, and I2A beats standard baselines on all tasks, with the largest gap on sparse-reward tasks. The report notes I2A is less than an order of magnitude slower per interaction than the model-free baseline, with compute growing linearly in rollout count and depth.

## Practical use

Useful for model-based RL researchers studying how agents can learn to 'interpret' imperfect environment models rather than trusting their predictions directly. Architecture details (rollout encoder, distilled rollout policy, copy-model ablations, Sokoban and MiniPacman setups and hyperparameters) support reproduction or design of similar imagination-augmented architectures, and the MCTS comparison serves as a planning-efficiency reference.

## Evidence and limitations

Experiments are limited to the discrete grid environments Sokoban and MiniPacman trained on low-dimensional pixels; the report does not validate on continuous control or higher-dimensional real-world domains. The environment model requires trajectories from a partially pretrained agent, whose pretraining frames count toward data efficiency but must be accounted separately; I2A has higher inference cost than the model-free baseline; combining I2A with Monte Carlo search to reach 95% relies on a near-perfect model and does not apply to approximate models; and in the 'model within a model' approach the report assumes the model is nearly equivalent to the environment, which is expected to fail with imperfect models.

[Source](https://arxiv.org/pdf/1707.06203)
