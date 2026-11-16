---
article_id: 5363810cd9c6d9b031db
source_content_hash: f303bffbd4b192230d4ef7982781cdf05bd282492d0e14116edf2bbc9fdc5445
source_summary_hash: 112a45ee4f211de1d2d1a61eef00b1f9aea10925456ef8c369552f42d1212c15
generated_at: '2026-11-16T11:12:40+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Rewarding an agent for deliberately changing these statistics, leads
  to diverse exploration
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:40+00:00'
  input_hash: 8280c7da990ae321a360d7090de86772567184122adb510c7b3cce3a1cf8663e
---

# Simple Sensor Intentions Encourage Exploration Through Color-Statistic Rewards

This short introduction dated May 12, 2020 states that Simple Sensor Intentions (SSIs) derive high-level image statistics through color masking and reward an agent for deliberately changing them, leading to diverse exploration and behaviors such as grasping or lifting objects. The example skills were learned from scratch using only pixels and proprioception, with sparse external rewards and SSIs as the sole auxiliary tasks; demonstrations included a robot grasping changing objects and catching a yellow ball in a large cup.

## Practical use

It presents a simple auxiliary-task idea for exploration with visual inputs and sparse rewards, allowing researchers to examine whether statistic-change rewards induce manipulation behavior.

## Evidence and limitations

The brief page provides no training details, quantitative comparisons, or ablations. Example videos do not establish skill success rates, generalization, or advantages over other exploration methods.

[Source](https://deepmind.google/blog/simple-sensor-intentions-for-exploration)
