# Seedream 2.0: A Native Chinese-English Bilingual Image Generation Foundation Model

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/95f8f877d5dc4ea5c870b3dded31dc3c18e4f61ce6f51ef2bf82626e9a5c1968.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-03-10

This is ByteDance Seed Vision team's technical report on Seedream 2.0, a bilingual (Chinese-English) text-to-image diffusion model. It uses a DiT architecture (following SD3's MMDiT design), a proprietary decoder-only bilingual LLM as the text encoder, a Glyph-aligned ByT5 character-level encoder for text rendering, and Scaled RoPE to generalize to unseen resolutions. Pretraining combines high-quality, distribution-maintained, Chinese-knowledge-injected, and active-learning-augmented data with general and specialized (art, typography, surreal) bilingual captioning systems; post-training proceeds through CT, SFT, RLHF with three reward models (image-text alignment, aesthetics, text rendering), Prompt Engineering, and a Refiner stage, where PE improved aesthetics by 30% and alignment by 5%. On the team's Bench-240, it achieved the highest ELO score in both Chinese and English; Chinese text rendering reached 78% accuracy and 82% hit rate, clearly beating MiracleVision 5.0 and Kolors 1.5, and it led on a 350-prompt Chinese-elements benchmark for response rate and Chinese aesthetics. It also adapts into an instruction-based image editing model, SeedEdit, using multi-expert data fusion and Face-Aware Loss for face identity preservation.

## Practical use

Useful as an engineering reference for building or evaluating bilingual (especially Chinese) text-to-image systems, covering data pipeline design, fine-tuning LLM text encoders within diffusion models, multi-reward-model RLHF, and benchmarks for text rendering and Chinese cultural features.

## Evidence and limitations

Performance figures come from team-built benchmarks (Bench-240, a 180-prompt text-rendering benchmark, a 350-prompt Chinese-elements benchmark) and self-reported metrics (including internal Internal-Align/Internal-Aes models), with comparisons against model versions from late 2024 to early 2025 that may not reflect later releases; automated evaluation covered only English prompts, and ELO is based on ~500k pairwise votes as a subjective preference measure. SeedEdit results were validated on 160 images, and all capability claims reflect the official report at the time.

[Source](https://arxiv.org/pdf/2503.07703)
