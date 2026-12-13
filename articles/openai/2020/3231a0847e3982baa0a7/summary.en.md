---
article_id: 3231a0847e3982baa0a7
source_content_hash: c83c6138d4c97a46cd2a8d5ccaba090bfd05ac6635afbbd7db962270de4be8e6
source_summary_hash: 99cdfd403c4aa969d6322e1f2f4d9bfff29b4efb8d52f2bbd0306c38b7aeeb62
generated_at: '2026-12-13T13:21:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Leveraging Procedural Generation to Benchmark Reinforcement Learning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:22:15+00:00'
  input_hash: 59dd8203be8d401f925c13060ea339554417bbbb58c9d75f0dd5b4ab57e72309
---

# Leveraging Procedural Generation to Benchmark Reinforcement Learning

This ICML 2020 paper introduces the Procgen Benchmark: 16 procedurally generated game-like environments for evaluating both sample efficiency and generalization in RL, with separately generatable training and test level sets per environment. Environments use a unified 15-dim discrete action space and 64x64x3 RGB observations, support easy/hard difficulty modes, and over 99% of levels are considered solvable. The default protocol trains PPO for 200M timesteps (~24 GPU-hours plus 60 CPU-hours), and generalization evaluation recommends training on 500 levels with zero-shot testing on unseen levels. Key findings: agents overfit badly on small training sets, needing up to 10,000 levels to close the generalization gap; training on a fixed level sequence yields good training performance but near-zero test performance; scaling IMPALA-CNN channels (x1/x2/x4) improves both sample efficiency and generalization while Nature-CNN barely trains; PPO is overall more stable than Rainbow, though Rainbow is better on some environments.

## Practical use

Usable as an open-source benchmark for RL generalization and sample-efficiency research (code at github.com/openai/procgen), with full hyperparameters, normalized score definitions, and experiment protocols for direct reproduction; its training-set-size and model-scale ablations also serve as reference for method design choices.

## Evidence and limitations

Results are based on specific implementations of PPO and Rainbow with only limited hyperparameter sweeps; environments emphasize Atari/Gym Retro-style visual recognition and motor control, with exploration and memory demands avoided by default (requiring separate variants). Protocol choices like 200M timesteps and 500 levels are experimental conventions rather than optimal standards, and generalization conclusions may not extend to more complex or continuous-control settings.

[Source](https://arxiv.org/pdf/1912.01588)
