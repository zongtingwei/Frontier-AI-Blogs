---
article_id: 1faeb6d01263ea1fbb87
source_content_hash: 423bec62b484a2666e6d53251bd9ad872b4bec3dd8f2d79332184fa4e3c035b3
source_summary_hash: e1e4f2458fe26d4876cb9800a146dc7ec51191adf3f872641a2ab04f8207dad9
generated_at: '2026-11-13T10:56:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: decouples the length of those weight vectors from their direction.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 8ccc2dc0ce5cc617dab6a41936ff237cb62f6e8cdfc6ae9b7c507ede1324b1d5
---

# Weight Normalization: A Simple Reparameterization to Accelerate Training of Deep Neural Networks

The article proposes weight normalization, which decouples the length of neural network weight vectors from their direction to improve optimization conditioning and speed up stochastic gradient descent convergence. Inspired by batch normalization, it avoids introducing dependencies between mini-batch samples; the authors report low computational overhead, retention of much of batch normalization's speedup, and applications in supervised image recognition, generative modeling, and deep reinforcement learning.

## Practical use

Offers a reparameterization approach suited to recurrent networks and noise-sensitive training tasks, serving as a reference for comparing normalization methods and optimization efficiency.

## Evidence and limitations

The summary provides no speedup figures, specific configurations, or accuracy changes per task; applicability and advantages cannot be directly extrapolated to all networks and training conditions.

[Source](https://openai.com/index/weight-normalization)
