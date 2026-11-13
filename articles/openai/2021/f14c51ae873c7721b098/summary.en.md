---
article_id: f14c51ae873c7721b098
source_content_hash: 0b093b7707cc84373cfc79527884caf6aa3f551079188499da3bf3e9036a7e7a
source_summary_hash: c2260bbeeca55f4fc5026b6ac532026beec82b06cf280bf12f707f8ad9e0d406
generated_at: '2026-11-13T10:50:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It receives both the text and the image as a single stream of data
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:58+00:00'
  input_hash: eb3ace63487f6b8ef2e4df9ec0f07dcd84375b3db1bd7f05e6af21c7fcf0c985
---

# DALL·E: Creating images from text

The article introduces the original DALL·E, a 12-billion-parameter autoregressive Transformer trained on text-image pairs that encodes words and images into a single sequence. Officially demonstrated capabilities include concept combination, anthropomorphic generation, viewpoint and style control, and inpainting of specific regions, with explorations of image transformations and visual analogies. For interactive demos, CLIP ranked 512 samples per prompt and selected the top 32.

## Practical use

Helps understand the unified sequence modeling approach of early text-to-image generation and the roles of attribute binding, compositional generation, and candidate re-ranking.

## Evidence and limitations

Control over multi-object attributes and spatial relations is unreliable, and paraphrases of prompts can also fail; showcased results were re-ranked and cannot be treated as single-generation success rates, and the societal impact analysis was still planned at the time.

[Source](https://openai.com/index/dall-e)
