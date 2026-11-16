# Seed Research | GR-3 Released: A Generalist Robot Model for Generalization, Long-Horizon Tasks, and Bi-Manual Deformable Object Manipulation

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-22

ByteDance Seed's official blog introduces GR-3, a 4B-parameter vision-language-action (VLA) model using a mixture-of-transformers architecture and a flow-matching-based diffusion transformer action module. Its training combines teleoperated robot trajectories, human trajectories collected via VR devices (about 450 per hour versus 250 for teleoperation), and public vision-language data, and the model can be fine-tuned to new tasks with only a small number of human trajectories. The companion ByteMini robot has 22 degrees of freedom and a spherical wrist design. In official experiments across 99 objects and 861 pick-and-place trials, GR-3 achieved 98.1% instruction-following and 96.3% success in the basic setting, with 17.8% higher success on unseen objects than the baseline π0; it exceeded 95% average progress on table bussing and reached 86.7% on hanging clothes, and 10 human trajectories per object raised unseen-object success from below 60% to above 80%.

## Practical use

Offers a reference for data strategies and evaluation design in robot manipulation models, showing how web-scale vision-language data, VR human trajectories, and robot trajectories are combined in VLA training; the ablations (with/without co-training, π0 baseline) provide quantitative evidence.

## Evidence and limitations

The results are ByteDance Seed's self-reported official tests conducted in their own lab setups and are not independently verified by third parties. The company acknowledges the model still errs on unseen instructions with novel concepts and grasping objects of new shapes, and reinforcement learning remains a future plan rather than completed work.

[Source](https://seed.bytedance.com/en/blog/seed-research-gr-3-released-a-generalist-robot-model-for-generalization-long-horizon-tasks-and-bi-manual-deformable-object-manipulation)
