---
article_id: 740aa8b36f962c482d6b
source_content_hash: 91ad2eb7dbba8724160398b824fea4de712ece1d7e71a867fe491ae7da1677f7
source_summary_hash: 978f1c1dc2df81f9cb5164c199e60bd2c552c87bf1de3f0793ab90816835acc2
generated_at: '2026-11-16T12:47:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a new model, Qwen VLo, a unified multimodal understanding and generation
  model
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:14+00:00'
  input_hash: e8ac2e8612021d7f7485db25f7d9acc8b2e7cb7a1f9382b606d6abd8aeae2708
---

# Qwen VLo: Preview of a Unified Multimodal Understanding and Generation Model

The blog introduces Qwen VLo, a preview unified multimodal understanding and generation model accessible via Qwen Chat. It uses a progressive left-to-right, top-to-bottom generation mechanism and supports open-ended instruction-based editing (style transfer, background changes, text editing, object edits), detection/segmentation/edge-map generation, dynamic resolution with arbitrary aspect ratios (extreme 4:1 or 1:3 ratios not yet officially launched at the time), multilingual (Chinese/English) instructions, and multi-image input (also not yet launched). The blog acknowledges limitations including inaccuracies, inconsistency with the original image, and instruction non-compliance.

## Practical use

Shows how a unified understanding-generation model can perform perception tasks (segmentation, edge detection) via editing instructions and complex composite generation like posters; the progressive mechanism suits text-heavy image tasks requiring fine control.

## Evidence and limitations

Preview stage with officially acknowledged instability and inaccuracies; multi-image input and extreme aspect ratios were not officially released at the time; demo images are qualitative.

[Source](https://qwenlm.github.io/blog/qwen-vlo)
