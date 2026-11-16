---
article_id: 48f3b1e45618b47845e9
source_content_hash: a132e15f7dd5a241c29ac000ae37bd877f43296561b7eb47225523b660c64788
source_summary_hash: 41aa0555b4bce72c5e41f1abb5c2d4bb08f732520794adb0fd1aa8f6bbaa42b0
generated_at: '2026-11-16T11:12:20+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: there is in fact a variant of Bellman's equation which predicts all
  possible outcomes
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:20+00:00'
  input_hash: f441cd722f46e414beb20fdad4c0ffc3f8f66511b59a27018b1e60aa9996e509
---

# Distributional Reinforcement Learning Beyond Average Rewards

The blog introduces reinforcement learning that models the full value distribution rather than only average reward, using a distributional form of Bellman's equation to retain distinct outcomes. The researchers replaced DQN's single output with 51 possible values and changed the learning rule, reporting 75% of a trained DQN's performance in 25% of the time and substantially outperforming comparable approaches. Atari experiments also show how distributions can represent uncertainty from partial observability and the agent's own behavior.

## Practical use

Offers a concrete method and experimental reference for distinguishing safe and risky choices, disentangling sources of randomness, and designing auxiliary predictions and distributional value learning.

## Evidence and limitations

The evidence comes from the paper's experiments, including Atari 2600, and the authors describe the approach as early-stage. Equivalent gains cannot be assumed for every environment or real-world task.

[Source](https://deepmind.google/blog/going-beyond-average-for-reinforcement-learning)
