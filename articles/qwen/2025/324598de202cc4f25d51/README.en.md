# Qwen-Image-Layered: Layered Decomposition for Inherent Editability

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-19

The blog introduces Qwen-Image-Layered, a model that decomposes an input image into multiple RGBA layers. Each layer can be manipulated independently, and the blog's examples include recoloring, person replacement, text editing, object removal, lossless upscaling, and object movement. The model supports variable layer counts (e.g., 3 or 8 layers), and any layer can be recursively decomposed further.

## Practical use

Readers can learn the layered-decomposition approach to image editing, see official examples of recoloring, replacement, scaling, and movement, and access the arXiv paper (2512.15603) to evaluate fit for image-editing projects.

## Evidence and limitations

All results come from official blog example images with no quantitative benchmarks provided; the original post does not state limitations on layer-count choice, edit quality, or applicable image types.

[Source](https://qwen.ai/blog?id=qwen-image-layered)
