---
article_id: caf486b3310344a5e015
source_content_hash: 8ecd59a55e0b2021954691f5b2f7e1adb33e38b3e654bd9834a5514283e4f707
source_summary_hash: 0104847779889aeffb23046c261b3c4d9b5c90d0724df011b574b6c9e0fc3d25
generated_at: '2026-11-16T11:07:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: even a modest increase in this parallelisation (4 actors) results in
  an agent that takes under half the time
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:13+00:00'
  input_hash: cd5841cf1c2035c237acf99070d6cdafdd441be95a4be8522a77fd26b3953753
---

# Acme: DeepMind's open-source distributed reinforcement learning framework

The blog introduces Acme, DeepMind's open-source RL framework aiming at reproducibility of methods and results, simpler algorithm design, and more readable agent code. Its design splits agents into 'acting' and 'learning from data' components, enabling seamless transitions between small- and large-scale experiments; it ships with Reverb, a purpose-built data storage system for experience replay (also supporting FIFO and priority queues), plus single-process implementations of agents like D4PG, MPO, DQN, and R2D2, benchmarked on the control suite, Atari, and bsuite.

## Practical use

Lets researchers and students experiment small-scale and scale to distributed training with the same acting/learning code; even modest parallelisation (4 actors) cuts the time to learn an optimal policy to under half on small control domains.

## Evidence and limitations

The first release focused on single-process agents; the parallelisation speedups reported apply to specific environments and tasks (e.g., D4PG on continuous control and Atari) and may not generalise equally.

[Source](https://deepmind.google/blog/acme-a-new-framework-for-distributed-reinforcement-learning)
