---
article_id: 33b0466cbc59e0596fab
source_content_hash: 9be447ee250e2d262ec38be4f8f129f120cbf661c852248f085ff8f5a55b45d5
source_summary_hash: 04b00f618c7ac5a5131d9dcdeef781888a8190950b5d1da16e37bd9a4a06f102
generated_at: '2026-11-16T08:48:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GR-3 outperforms the baseline model π0 by 17.8% in the success rate
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:56+00:00'
  input_hash: 9b0ebdb122616033f104e133806ca0cac0f637f834ec248fbd1255fb75e5d8a7
---

# Seed Research | GR-3 Released: A Generalist Robot Model for Generalization, Long-Horizon Tasks, and Bi-Manual Deformable Object Manipulation

ByteDance Seed's official blog introduces GR-3, a 4B-parameter vision-language-action (VLA) model using a mixture-of-transformers architecture and a flow-matching-based diffusion transformer action module. Its training combines teleoperated robot trajectories, human trajectories collected via VR devices (about 450 per hour versus 250 for teleoperation), and public vision-language data, and the model can be fine-tuned to new tasks with only a small number of human trajectories. The companion ByteMini robot has 22 degrees of freedom and a spherical wrist design. In official experiments across 99 objects and 861 pick-and-place trials, GR-3 achieved 98.1% instruction-following and 96.3% success in the basic setting, with 17.8% higher success on unseen objects than the baseline π0; it exceeded 95% average progress on table bussing and reached 86.7% on hanging clothes, and 10 human trajectories per object raised unseen-object success from below 60% to above 80%.

## Practical use

Offers a reference for data strategies and evaluation design in robot manipulation models, showing how web-scale vision-language data, VR human trajectories, and robot trajectories are combined in VLA training; the ablations (with/without co-training, π0 baseline) provide quantitative evidence.

## Evidence and limitations

The results are ByteDance Seed's self-reported official tests conducted in their own lab setups and are not independently verified by third parties. The company acknowledges the model still errs on unseen instructions with novel concepts and grasping objects of new shapes, and reinforcement learning remains a future plan rather than completed work.

[Source](https://seed.bytedance.com/en/blog/seed-research-gr-3-released-a-generalist-robot-model-for-generalization-long-horizon-tasks-and-bi-manual-deformable-object-manipulation)
