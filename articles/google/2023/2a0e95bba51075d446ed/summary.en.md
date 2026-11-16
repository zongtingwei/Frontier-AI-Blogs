---
article_id: 2a0e95bba51075d446ed
source_content_hash: eeb7274770e8913372a97eebe578bdb9b765ec573c6c8f41c7ed218e2763b2e0
source_summary_hash: c34942377fe3ff29aa75dd957c9ef046e4df685231b54d6fd2997ef84e74b847
generated_at: '2026-11-16T11:12:06+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Together with partners from 33 academic labs we have pooled data from
  22 different robot types
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:06+00:00'
  input_hash: 204d15846977809d9f49bf567ff2df0e9757a3425bbe510544d4ff023ae3c60b
---

# Open X-Embodiment Advances Learning Across Robot Types

Google DeepMind and 33 academic laboratories pooled data from 22 robot types to create Open X-Embodiment, covering more than 500 skills, 150,000 tasks, and over one million episodes, and used it to train RT-1-X and RT-2-X. The official report states that RT-1-X achieved an average 50% improvement in success rate over robot-specific methods across five commonly used robots in five laboratories, while RT-2-X was three times as successful as RT-2 on emergent-skill tests and showed better understanding of spatial relationships.

## Practical use

The dataset and RT-1-X checkpoint released at the time support cross-embodiment training, transfer evaluation, and reproducible baselines, reducing the burden on individual laboratories to collect demonstrations from many robots.

## Evidence and limitations

Results come from official evaluations on selected partner tasks; the 50% figure is an average relative improvement and does not generalize to every environment. New abilities from cross-platform co-training depended on a sufficiently high-capacity architecture, and safe general-purpose deployment was not demonstrated.

[Source](https://deepmind.google/blog/scaling-up-learning-across-many-different-robot-types)
