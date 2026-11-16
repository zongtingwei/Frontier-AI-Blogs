# GR-RL: A Breakthrough in Dexterous Manipulation, Achieving the First Real-Robot Shoe Lacing with Reinforcement Learning

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-02

ByteDance's Seed team introduces GR-RL, a framework for long-horizon, high-precision dexterous manipulation that completes shoe lacing on a real robot. The method has three stages: offline RL with counterfactual negative-sample labeling of teleoperated trajectories via a critic model to filter low-quality segments; data augmentation using bimanual mirror symmetry; and online exploration via a 51.5M-parameter noise predictor in latent space with dual-buffer policy fine-tuning of a flow model policy. The team reports success rates of 61.6% after data filtering, 72.7% after mirror augmentation, and 83.3% after roughly 150 rounds of real-robot online RL, with emergent behaviors like automatic retries and scene adjustments.

## Practical use

Shows a concrete training recipe for VLA models on deformable-object, millimeter-precision, long-horizon tasks, with engineering details on negative-sample construction, mirror augmentation, latent-space exploration, and dual-buffer online RL that can be referenced for reproduction or transfer to similar manipulation tasks.

## Evidence and limitations

Success rates come from company-reported real-robot experiments in a blog post, limited to the shoe-lacing task on the ByteMini-v2 platform; no independent evaluation of cross-task generalization or other environments is provided.

[Source](https://seed.bytedance.com/en/blog/gr-rl-a-breakthrough-in-dexterous-manipulation-achieving-the-first-real-robot-shoe-lacing-with-reinforcement-learning)
