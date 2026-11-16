---
article_id: 742727b72450844e0d83
source_content_hash: 7a3bf593eb37aecb5f7857b1cd16125d8f2556a293194cc034d24826bad3b6e5
source_summary_hash: c75c0b0efa72b635966680dbbee57de63fe6a18da2b67b1ae9c3636e0e8d1e19
generated_at: '2026-11-16T11:12:39+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Our results demonstrate that a combination of simulation and real-world
  data
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:39+00:00'
  input_hash: d93e7994af2b468a56a8ed268e55da32f2107bd7f9ad35d32608b3fad0300bc4
---

# RGB-Stacking: A Benchmark for Vision-Based Robotic Multi-Object Stacking

RGB-Stacking requires a robotic arm to stack a red object on a blue object within 20 seconds while a green object acts as an obstacle and distraction. Five object triplets with different geometries test grasping, flipping, balancing, and precise alignment. The pipeline has three stages: training a teacher with MPO from simulator states; training a vision policy using images, proprioception, domain randomization, and distillation; and improving it offline with real-robot data using CRR. For Skill Mastery, performance rose from 79% in simulation and 68% zero-shot on real robots to 82% after real-data improvement; Skill Generalisation reached 54% on real robots, while a hand-coded scripted baseline achieved 51%. The team also released a simulated environment, real-cell designs, 3D-printable object models, and robotics libraries.

## Practical use

Provides reproducible task divisions, a three-stage training pipeline, and physical-environment designs for research on multi-object manipulation, sim-to-real transfer, and offline policy improvement, while serving as a baseline for generalization to new objects.

## Evidence and limitations

Results are limited to the five test triplets and this experimental configuration. A substantial gap remains between mastery and generalization, and generalization to novel objects remains unsolved. The preprint and official results do not guarantee performance on other robots, objects, or real-world settings.

[Source](https://deepmind.google/blog/stacking-our-way-to-more-general-robots)
