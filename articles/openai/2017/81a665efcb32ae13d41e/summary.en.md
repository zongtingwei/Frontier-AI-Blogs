---
article_id: 81a665efcb32ae13d41e
source_content_hash: 432a0c479e964be492705c400204b99742895570dd57325538c40cff632cf86d
source_summary_hash: a939a04c9fe09ce0f365789537a2cda3cfa114076ceb9a4e9ae9a4aa5076fe56
generated_at: '2026-11-13T10:51:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the critic is trained on full states while the actor (or policy) gets
  rendered images as input.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 7b032890c0c156c4b6a40ec6d5ddbaa9b6bcccd85d890f3b76ce5478255b6051
---

# Asymmetric actor critic for image-based robot learning

The abstract proposes asymmetric actor-critic training: the critic uses the full simulator state while the actor receives only rendered RGBD images, exploiting extra simulator information to train policies for partially observable control. The paper reports significant performance improvements across several simulated tasks and, combined with domain randomization, physical robot experiments on grasping, pushing, and moving blocks; no real-world data was used during training for transfer.

## Practical use

It offers a design reference for visual control: use full state during training and rely only on images at deployment, useful for planning sim-to-real transfer experiments.

## Evidence and limitations

The page provides only an abstract, without success rates, task scale, or control details; not training on real data does not guarantee transfer to all real environments.

[Source](https://openai.com/index/asymmetric-actor-critic-for-image-based-robot-learning)
