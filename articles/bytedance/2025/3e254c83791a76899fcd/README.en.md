# GR-3 generalist robot model and ByteMini experimental results

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-22

ByteDance Seed released GR-3, a 4B vision-language-action model using MoT and a flow-matching-based DiT, trained on robot teleoperation trajectories, VR human trajectories, and public vision-language data, alongside the 22-DoF ByteMini robot. Across official pick-and-place tests covering 99 objects and 861 experiments, GR-3 achieved a 96.3% basic success rate and exceeded π0 by 17.8% on unseen objects; only 10 VR trajectories per object raised success from below 60% to above 80%. Average progress exceeded 95% for table bussing and reached 86.7% for cloth hanging.

## Practical use

Its architecture, three-source co-training, and data-efficient human-trajectory fine-tuning provide experimental references for generalist manipulation, long-horizon tasks, and bi-manual deformable-object research.

## Evidence and limitations

The results came from official experiments on specific tasks and baselines and do not establish performance across general household settings. The team acknowledged errors on unseen instructions involving new concepts or objects, difficulty grasping unseen shapes, and possible failure in out-of-distribution surprises; scaling data and parameters and adding reinforcement learning remained future plans.

[Source](https://seed.bytedance.com/en/blog/gr-3-released-a-generalist-robot-model-for-generalization-long-horizon-tasks-and-bi-manual-deformable-object-manipulation)
