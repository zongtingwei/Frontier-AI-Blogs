# GR-RL Improves VLA Shoelace-Threading Success with Real-World Reinforcement Learning

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-02

GR-RL addressed suboptimal demonstrations and the mismatch between training and executed actions by adding a Critic Transformer to a VLA, followed by offline data filtering, mirrored dual-arm augmentation, and online steering reinforcement learning. The team's experiments reported that success in threading an entire shoe on ByteMini-v2 rose from 45.7% for GR-3 to 61.6%, 72.7%, and finally 83.3%, with approximately 150 real-world trajectories used online. The team also observed retries after dropped laces and adjustments of difficult initial placements.

## Practical use

The construction of counterfactual failure trajectories, Q-value filtering, latent-space noise exploration, and dual replay buffers provide research references for long-horizon, millimeter-precision manipulation of deformable objects. The sparse reward and three-view observation setup clarify the experimental conditions.

## Evidence and limitations

The results came from the team's real-robot experiments on one robot and one specific shoelace task and do not establish performance on other robots, household tasks, or general manipulation. The team reported behavioral drift and instability during online learning, potentially related to the lightweight noise predictor and credit assignment in latent space; distilling experience back into the base VLA remained a future proposal.

[Source](https://seed.bytedance.com/zh/blog/gr-rl-%E5%8F%91%E5%B8%83-%E7%AA%81%E7%A0%B4-vla-%E7%B2%BE%E7%BB%86%E6%93%8D%E4%BD%9C%E7%93%B6%E9%A2%88-%E9%A6%96%E6%AC%A1%E5%AE%9E%E7%8E%B0%E7%9C%9F%E6%9C%BA%E5%BC%BA%E5%8C%96%E5%AD%A6%E4%B9%A0%E7%A9%BF%E9%9E%8B%E5%B8%A6)
