# Depth Anything 3: A Single-Transformer Architecture for Spatial Reconstruction from Any Views

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-27

ByteDance's blog introduces Depth Anything 3 (DA3), a visual spatial reconstruction model. Using a single Transformer with input-adaptive cross-view self-attention and a dual DPT head, it directly predicts depth and ray maps in a unified depth-ray representation without iterative optimization. The company reports an average 35.7% improvement over the prior SOTA VGGT in camera pose accuracy, a 23.6% gain in geometric reconstruction accuracy, and new benchmarks on monocular depth estimation.

## Practical use

Readers can learn the model's minimalist design philosophy and unified depth-ray representation; the code, technical report (arXiv:2511.10647), and a HuggingFace demo are public, making them useful references for experiments or deployment in multi-view 3D reconstruction and monocular depth estimation.

## Evidence and limitations

The performance figures come from the company's self-reported evaluations, and the blog does not detail experimental setups or comparison conditions for each benchmark; reproducibility depends on the original repository.

[Source](https://seed.bytedance.com/en/blog/depth-anything-3-a-single-transformer-architecture-for-space-reconstruction-from-any-views)
