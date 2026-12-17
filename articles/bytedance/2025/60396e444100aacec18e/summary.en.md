---
article_id: 60396e444100aacec18e
source_content_hash: 59dfa1d2d83e95de897025b13ca0304af66dce33d46ddeb3a09e469eb0f43d55
source_summary_hash: 8d51c3c56a2f7f2af8981a215e4ee0b5dae929cc7dc52f97fb45c90d00bec82b
generated_at: '2026-12-16T12:54:07+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: It surpasses prior SOTA VGGT by an average of 35.7%
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:07+00:00'
  input_hash: 3e59235fe301222e1bfde89af4efe7f2a69975360bd0b3f05d53216903e9fc4c
---

# Depth Anything 3: Single-Transformer Spatial Reconstruction from Multiple Views

The blog introduces Depth Anything 3 (DA3), a visual spatial reconstruction model using one transformer, input-adaptive cross-view self-attention, and a dual-DPT head to predict depth and ray maps from visual tokens. Its unified depth-ray representation covers core 3D geometry without task-specific modules. The official report states that DA3 exceeds the previous SOTA model VGGT by an average of 35.7% in camera-pose accuracy and 23.6% in geometric-reconstruction accuracy, while also advancing monocular depth-estimation benchmarks.

## Practical use

It offers a comparatively simple architecture and unified output representation for reconstruction from arbitrary views. At the time of publication, the blog also provided a technical report, code, and demo links for method inspection and reproduction.

## Evidence and limitations

This short official introduction does not list datasets, metric definitions, computational costs, or task-level results, so the 35.7% and 23.6% figures must be read under the official comparison framing. The page is incomplete, and no additional capabilities or independent verification can be inferred.

[Source](https://seed.bytedance.com/en/blog/depth-anything-3-a-single-transformer-architecture-for-space-reconstruction-from-any-views)
