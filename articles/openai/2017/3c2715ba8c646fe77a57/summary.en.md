---
article_id: 3c2715ba8c646fe77a57
source_content_hash: 52939bcf5e44700cff9c1fb8ab7124dc1881fd0d1c36dcad6139a6139e92f253
source_summary_hash: c830fb534ef6e1b1fecdd799fc552b1335c72f57627c16f6ce834a2b2ee0bb5d
generated_at: '2026-12-18T02:48:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: learns a hierarchical policy where a master policy switches between
  a set of sub-policies
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:52+00:00'
  input_hash: 0321529c941aae95e8996e605c85ffb74ba58751dad2d3428b66fd3dcb72615e
---

# Learning a Hierarchy

This post introduces MLSH (meta-learning shared hierarchies), OpenAI's hierarchical reinforcement learning algorithm, in which a master policy switches among sub-policies every N timesteps (e.g., N=200), compressing roughly 2000 low-level action steps into about 10 high-level actions. The algorithm is trained on a distribution of 9 AntMaze (MuJoCo Ant) mazes, sharing sub-policies and repeatedly training a new master policy for each sampled task; it automatically discovers sub-policies for walking in different directions and crawling, enabling fast learning on unseen navigation tasks.

## Practical use

Shows how meta-learning over a task distribution can automatically discover hierarchical policy structure without hand-designed hierarchies; the post includes MLSH training code and self-built MuJoCo evaluation environments for reproduction or further research.

## Evidence and limitations

Experiments are limited to the AntMaze navigation-style tasks described in the post (a distribution of 9 mazes); results are officially reported, with no other task domains or third-party validation covered.

[Source](https://openai.com/index/learning-a-hierarchy)
