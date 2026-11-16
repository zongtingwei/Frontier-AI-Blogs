# Qwen-Image-2.1 Released: A Compact, Efficient Model Unifying Image Generation and Editing

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-20

The blog introduces the open-source Qwen-Image-2.1 model, which unifies text-to-image generation and image editing, with a visual generation component containing just 7B parameters and 32 Single-Stream DiT layers. It supports native transparent image generation and editing, extraction of RGBA subjects from photos, and a mixed-granularity attention architecture with KV cache reuse to improve inference efficiency. Editing supports up to 10 reference images and local changes guided by circles, scribbles, or separate masks, alongside improvements in portrait identity preservation, product consistency, text rendering, portrait lighting, and other aspects of image quality.

## Practical use

The features and examples cover transparent layers, composition from multiple reference images—including group portraits, virtual try-on, and interior arrangement—and local editing, helping readers assess suitability for design assets, e-commerce displays, and visual storytelling. Model weights are available on GitHub, Hugging Face, and ModelScope.

## Evidence and limitations

The claims come from the official blog, with performance comparisons based on Qwen-Image-Bench and no third-party verification provided. Editing examples are selected by the authors, actual results vary by task, and the blog provides neither detailed quantitative evaluation data nor numerical inference timings.

[Source](https://qwen.ai/blog?id=qwen-image-2.1)
