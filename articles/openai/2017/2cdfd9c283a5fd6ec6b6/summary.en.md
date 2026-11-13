---
article_id: 2cdfd9c283a5fd6ec6b6
source_content_hash: 837585d71528955a5ebb386f2c74d96c2d055f21658a10beaa4d12f32dc4cde2
source_summary_hash: 3f1e505864430845090fa2ce45e2ef7b0ff9795fb3c89f34576315dfc6fc3e4c
generated_at: '2026-11-13T10:54:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our system can learn a behavior from a single demonstration delivered
  within a simulator
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:11+00:00'
  input_hash: d6de357eaff09e0e3420c860ae3f2d9379df6050383513b9d621fb4e08dc3018
---

# Robots That Learn

The article describes a system trained entirely in simulation and deployed on a physical robot that can perform block-stacking tasks from different initial configurations based on a single VR demonstration. It combines a vision network that estimates object positions (trained with randomized simulated images) and an imitation network that understands demonstrations (trained on paired trajectories of the same task, using attention to handle demos of varying length). The authors also found that injecting moderate noise into scripted policy outputs and providing recovery examples after errors were important for learning robust stacking behavior.

## Practical use

Provides concrete design references for combining vision sim-to-real transfer, single-demonstration conditioned control, and recovery behavior training, especially for analyzing how training data supports task generalization.

## Evidence and limitations

A single demonstration refers to a new-task input at test time; training still used dozens of tasks with thousands of demonstrations each. Physical demonstrations are mainly block stacking and do not indicate general manipulation ability.

[Source](https://openai.com/index/robots-that-learn)
