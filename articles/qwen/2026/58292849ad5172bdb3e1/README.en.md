# Qwen-Image-2.1 Unifies Image Generation and Editing

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-20

The blog introduced the open-source Qwen-Image-2.1, whose visual generation component contains 32 Single-Stream DiT layers and seven billion parameters and unifies text-to-image generation with editing. Mixed-granularity attention applies token-level causal masking to text and chunk-level masking to images, while KV cache reuse reduces overhead in multi-image editing. The model natively generates and edits transparent images, extracts RGBA subjects from photographs, accepts up to ten reference images, supports circle or separate-mask local editing, and addresses portrait and product consistency, panoramas, infographics, and storyboards.

## Practical use

It supports evaluation of single-model workflows for transparent assets, multi-subject composition, virtual try-on, localized edits, and visual storytelling, and offers a reference design for caching static inputs to improve multi-image editing efficiency.

## Evidence and limitations

Claims about quality, texture, and efficiency rely mainly on official descriptions, examples, and Qwen-Image-Bench graphics. The text provides no complete scores, test conditions, or independent reproduction, so general superiority over other models cannot be established.

[Source](https://qwen.ai/blog?id=qwen-image-2.1)
