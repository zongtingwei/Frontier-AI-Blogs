---
article_id: 60396e444100aacec18e
source_content_hash: 9fe2d8592425f81237e64ed646be21237a8db81184e36b7c27b2334f1e1cb94e
source_summary_hash: 08d0aefb8b33e67aa1ce1bc4db3ededc799be5ffdf6bb9b88305611911051260
generated_at: '2026-11-16T08:45:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: surpasses prior SOTA VGGT by an average of 35.7% in camera pose accuracy
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:53+00:00'
  input_hash: 128c9da308df58a265a4b813a999f12c8f4972626f5407fbba3ceb8ecb03de72
---

# Depth Anything 3: A Single-Transformer Architecture for Spatial Reconstruction from Any Views

ByteDance's blog introduces Depth Anything 3 (DA3), a visual spatial reconstruction model. Using a single Transformer with input-adaptive cross-view self-attention and a dual DPT head, it directly predicts depth and ray maps in a unified depth-ray representation without iterative optimization. The company reports an average 35.7% improvement over the prior SOTA VGGT in camera pose accuracy, a 23.6% gain in geometric reconstruction accuracy, and new benchmarks on monocular depth estimation.

## Practical use

Readers can learn the model's minimalist design philosophy and unified depth-ray representation; the code, technical report (arXiv:2511.10647), and a HuggingFace demo are public, making them useful references for experiments or deployment in multi-view 3D reconstruction and monocular depth estimation.

## Evidence and limitations

The performance figures come from the company's self-reported evaluations, and the blog does not detail experimental setups or comparison conditions for each benchmark; reproducibility depends on the original repository.

[Source](https://seed.bytedance.com/en/blog/depth-anything-3-a-single-transformer-architecture-for-space-reconstruction-from-any-views)
