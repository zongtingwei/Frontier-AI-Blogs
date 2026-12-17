# GR-3: A Generalist Robot Model for Generalization and Long-Horizon Manipulation

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-22

GR-3 is a 4B vision-language-action model that uses MoT to integrate vision-language processing with DiT action generation. It is trained jointly on web vision-language data, VR-collected human trajectories, and teleoperated robot trajectories, and powers the 22-DoF ByteMini robot. In official experiments, its basic pick-and-place instruction-following and success rates were 98.1% and 96.3%; its success rate on unseen objects exceeded π0 by 17.8%, while average progress exceeded 95% for table bussing and reached 86.7% for cloth hanging.

## Practical use

It provides concrete approaches to VLA architecture, co-training on three data types, adapting to new objects with limited VR trajectories, and evaluating long-horizon and bimanual deformable-object tasks.

## Evidence and limitations

Results come from controlled team experiments with specified objects, environments, and tasks, not long-term reliability in open household settings. The team acknowledges errors on unseen instructions involving novel concepts or objects, difficulty grasping unseen shapes, and possible failure in out-of-distribution events such as slipping objects.

[Source](https://seed.bytedance.com/en/blog/seed-research-gr-3-released-a-generalist-robot-model-for-generalization-long-horizon-tasks-and-bi-manual-deformable-object-manipulation)
