# GR-RL: Continuous Real-Robot Shoe Lacing with Reinforcement Learning

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-02

The blog introduces ByteDance Seed's GR-RL, which uses a Critic Transformer to score actions and combines offline RL data filtering, dual-arm mirror augmentation, and online steering RL to address suboptimal demonstrations and the mismatch between training and execution. On ByteMini-v2, shoe-lacing success rose from 45.7% for GR-3 to 61.6%, 72.7%, and finally 83.3% across the stages, with about 150 real-world closed-loop exploration episodes online. The team also observed recovery behaviors such as retrying after a lace slipped.

## Practical use

It provides a concrete multi-stage recipe for long-horizon, millimeter-precision manipulation of deformable objects, including counterfactual failure samples, latent-space exploration, dual replay buffers, and stage-wise ablations.

## Evidence and limitations

The results are reported by the team for a specified eyelet-threading task on ByteMini-v2 with sparse rewards and do not establish generality across robots or tasks. Behavioral drift remains under sparse, noisy rewards, potentially because of limited noise-predictor capacity or difficult credit assignment in latent action space.

[Source](https://seed.bytedance.com/en/blog/gr-rl-a-breakthrough-in-dexterous-manipulation-achieving-the-first-real-robot-shoe-lacing-with-reinforcement-learning)
