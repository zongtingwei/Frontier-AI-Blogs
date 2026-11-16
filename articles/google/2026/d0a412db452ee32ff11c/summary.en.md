---
article_id: d0a412db452ee32ff11c
source_content_hash: 35c0d77252e4a1b3ecb3cae5cc17fb9b5849fb72bf747df6541d6851dd798c8d
source_summary_hash: 80c53a094489455bcb17d4e0e5a1e06b2ba52539a007afee081b5036a9ddd4c3
generated_at: '2026-11-16T11:07:00+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: up to 300x more efficient than previous methods
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:00+00:00'
  input_hash: 4f0e8cc84d5b75035ca8c06ac8f60ea10101b0a28258de3850668492a8c333f2
---

# D4RT: A Unified Model for 4D Scene Reconstruction and Tracking

Google DeepMind introduces D4RT (Dynamic 4D Reconstruction and Tracking), a unified encoder-decoder Transformer that processes video and uses a query mechanism answering "where is a given pixel located in 3D space at an arbitrary time, from a chosen camera view," enabling point tracking, point cloud reconstruction, and camera pose estimation within one framework. According to its technical report, it is 18x to 300x faster than prior methods, processing a one-minute video in about five seconds on a single TPU chip versus up to ten minutes for prior state-of-the-art methods.

## Practical use

Explains the query-based unified architecture for 4D reconstruction as an alternative to multiple specialized models, and its potential downstream uses in robotics, AR, and world models.

## Evidence and limitations

Efficiency and performance figures come from the official technical report (arXiv:2512.08924) self-reported evaluations; robotics and AR applications are blog outlooks without deployment validation.

[Source](https://deepmind.google/blog/d4rt-teaching-ai-to-see-the-world-in-four-dimensions)
