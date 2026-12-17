---
article_id: 33b0466cbc59e0596fab
source_content_hash: 3abd92abe2cff63f0d2d2dd2fb6143a1d29458419da692ed9151c757a43d37e9
source_summary_hash: d39f2b2748f64be8ca21d21026aa37708bd469c9bbc6cb9363c1068d1b518b5b
generated_at: '2026-12-16T12:54:03+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Seed GR-3 is a new vision-language-action (VLA) model provided by ByteDance
  Seed
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:03+00:00'
  input_hash: d557f2a97058b696f6b221b963d39f3e0b08dfe41b3eb49e66aa1367874dba35
---

# GR-3: A Generalist Robot Model for Generalization and Long-Horizon Manipulation

GR-3 is a 4B vision-language-action model that uses MoT to integrate vision-language processing with DiT action generation. It is trained jointly on web vision-language data, VR-collected human trajectories, and teleoperated robot trajectories, and powers the 22-DoF ByteMini robot. In official experiments, its basic pick-and-place instruction-following and success rates were 98.1% and 96.3%; its success rate on unseen objects exceeded π0 by 17.8%, while average progress exceeded 95% for table bussing and reached 86.7% for cloth hanging.

## Practical use

It provides concrete approaches to VLA architecture, co-training on three data types, adapting to new objects with limited VR trajectories, and evaluating long-horizon and bimanual deformable-object tasks.

## Evidence and limitations

Results come from controlled team experiments with specified objects, environments, and tasks, not long-term reliability in open household settings. The team acknowledges errors on unseen instructions involving novel concepts or objects, difficulty grasping unseen shapes, and possible failure in out-of-distribution events such as slipping objects.

[Source](https://seed.bytedance.com/en/blog/seed-research-gr-3-released-a-generalist-robot-model-for-generalization-long-horizon-tasks-and-bi-manual-deformable-object-manipulation)
