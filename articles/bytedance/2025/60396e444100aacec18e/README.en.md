# Depth Anything 3: Single-Transformer Spatial Reconstruction from Multiple Views

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-27

The blog introduces Depth Anything 3 (DA3), a visual spatial reconstruction model using one transformer, input-adaptive cross-view self-attention, and a dual-DPT head to predict depth and ray maps from visual tokens. Its unified depth-ray representation covers core 3D geometry without task-specific modules. The official report states that DA3 exceeds the previous SOTA model VGGT by an average of 35.7% in camera-pose accuracy and 23.6% in geometric-reconstruction accuracy, while also advancing monocular depth-estimation benchmarks.

## Practical use

It offers a comparatively simple architecture and unified output representation for reconstruction from arbitrary views. At the time of publication, the blog also provided a technical report, code, and demo links for method inspection and reproduction.

## Evidence and limitations

This short official introduction does not list datasets, metric definitions, computational costs, or task-level results, so the 35.7% and 23.6% figures must be read under the official comparison framing. The page is incomplete, and no additional capabilities or independent verification can be inferred.

[Source](https://seed.bytedance.com/en/blog/depth-anything-3-a-single-transformer-architecture-for-space-reconstruction-from-any-views)
