# Seedream 4.0: Unified Image Generation, Editing, and Reasoning-Based Creation

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-09

Seedream 4.0 unifies text-to-image generation and general editing, supporting multi-image references and outputs, visual-signal control, in-context reasoning, text rendering, adaptive aspect ratios, and generation up to 4K. Its DiT, high-compression VAE, and fine-tuned SeedVLM are combined with joint training throughout post-training. The official blog reports more than tenfold training and inference speed gains over Seedream 3.0, using adversarial distillation, distribution matching, quantization, and speculative decoding to accelerate generation and reduce steps.

## Practical use

The described functions apply to advertising retouching, character-derived design, floor-plan visualization, brand assets, and infographics. Its joint generation-editing training and multi-level inference optimizations also provide a reference for building and deploying multimodal creative systems.

## Evidence and limitations

Capabilities and speed are official release-time claims. The evaluation figures in the text provide no checkable numerical results or complete test settings, and examples do not establish consistency for every prompt. Claims such as 10-step sampling matching 50-step sampling are limited to the stated experiments, while 4K output and few-second 2K generation depend on the inference configuration.

[Source](https://seed.bytedance.com/en/blog/seedream-4-0-officially-released-beyond-drawing-into-imagination)
