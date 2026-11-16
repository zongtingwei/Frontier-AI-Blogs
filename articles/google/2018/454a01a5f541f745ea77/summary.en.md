---
article_id: 454a01a5f541f745ea77
source_content_hash: 5d8006aa18187b771b6433d533be9dfa09a10223580fed7b11fc416d6b917b1e
source_summary_hash: 24d0cde3bfe9a63010f20056da446ab00ed58907cd918ff1e242037484463638
generated_at: '2026-11-16T11:12:33+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Crucially, they learn to do this by themselves and without the need
  for human-labelled datasets
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:33+00:00'
  input_hash: 2e01f08d057b0d6e7e5824ba0cc5ac62072c1fe9d094b568b9d91f61d2b9a076
---

# Learning to Write Drawing Programs That Generate Images

The study gives a deep reinforcement-learning agent control of a painting program, including strokes, brush size, pressure, and color. It receives an adversarial reward based on a discriminator's ability to distinguish its drawings from real images, learning without human labels or demonstrations to generate MNIST-like digits, reproduce target images, and capture major facial traits such as shape, tone, and hairstyle. Its output is an interpretable sequence of simulated brush actions rather than direct pixels, suggesting possible transfer to similar painting environments.

## Practical use

It provides a training framework for visual program synthesis, interpretable generative models, and tool-using agents, with concrete environment and learned-reward designs.

## Evidence and limitations

The results are mainly demonstrations involving digits, characters, and portraits with limited strokes, without a unified quantitative image-quality evaluation. The authors describe this as only a small step toward flexible program synthesis, not evidence of human-like generalization or communication.

[Source](https://deepmind.google/blog/learning-to-write-programs-that-generate-images)
