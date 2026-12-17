---
article_id: dc8fffab9519a8ef8861
source_content_hash: 39bafd0f9aa22bc6bc710178544f52eaf674170834f0461e9537d099cec4d863
source_summary_hash: 342281c9ea0dd284b373e6bca24581a73f4a06ce55e533d3d0b6821f7efd7f4a
generated_at: '2026-12-16T12:54:02+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: GR-RL introduces a reinforcement learning framework that spans from
  offline data filtering
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:03+00:00'
  input_hash: b9848216ac07f7f2053e42790921e40d879b1dfa375a648747d4dfc5a6f787ef
---

# GR-RL: Continuous Real-Robot Shoe Lacing with Reinforcement Learning

The blog introduces ByteDance Seed's GR-RL, which uses a Critic Transformer to score actions and combines offline RL data filtering, dual-arm mirror augmentation, and online steering RL to address suboptimal demonstrations and the mismatch between training and execution. On ByteMini-v2, shoe-lacing success rose from 45.7% for GR-3 to 61.6%, 72.7%, and finally 83.3% across the stages, with about 150 real-world closed-loop exploration episodes online. The team also observed recovery behaviors such as retrying after a lace slipped.

## Practical use

It provides a concrete multi-stage recipe for long-horizon, millimeter-precision manipulation of deformable objects, including counterfactual failure samples, latent-space exploration, dual replay buffers, and stage-wise ablations.

## Evidence and limitations

The results are reported by the team for a specified eyelet-threading task on ByteMini-v2 with sparse rewards and do not establish generality across robots or tasks. Behavioral drift remains under sparse, noisy rewards, potentially because of limited noise-predictor capacity or difficult credit assignment in latent action space.

[Source](https://seed.bytedance.com/en/blog/gr-rl-a-breakthrough-in-dexterous-manipulation-achieving-the-first-real-robot-shoe-lacing-with-reinforcement-learning)
