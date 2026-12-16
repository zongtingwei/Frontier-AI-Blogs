---
article_id: e04900f4f3c13a6961d4
source_content_hash: 0edebe30f0d4c64eb735c3212e143815d1a2f610923cb385a5157a8cd967b525
source_summary_hash: 4cb60582e948696a227ce63c017092978cb3d51bcfab40aa49e690c27f7f3563
generated_at: '2026-12-16T04:24:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a native Chinese-English bilingual image generation foundation model
  that excels across diverse dimensions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:02+00:00'
  input_hash: 493166be0eeef5b34afd45a622a0c47f4a7a62c67dec25790194c35a2ae08164
---

# Seedream 2.0: A Native Chinese-English Bilingual Image Generation Foundation Model

This is ByteDance Seed Vision team's technical report on Seedream 2.0, a bilingual (Chinese-English) text-to-image diffusion model. It uses a DiT architecture (following SD3's MMDiT design), a proprietary decoder-only bilingual LLM as the text encoder, a Glyph-aligned ByT5 character-level encoder for text rendering, and Scaled RoPE to generalize to unseen resolutions. Pretraining combines high-quality, distribution-maintained, Chinese-knowledge-injected, and active-learning-augmented data with general and specialized (art, typography, surreal) bilingual captioning systems; post-training proceeds through CT, SFT, RLHF with three reward models (image-text alignment, aesthetics, text rendering), Prompt Engineering, and a Refiner stage, where PE improved aesthetics by 30% and alignment by 5%. On the team's Bench-240, it achieved the highest ELO score in both Chinese and English; Chinese text rendering reached 78% accuracy and 82% hit rate, clearly beating MiracleVision 5.0 and Kolors 1.5, and it led on a 350-prompt Chinese-elements benchmark for response rate and Chinese aesthetics. It also adapts into an instruction-based image editing model, SeedEdit, using multi-expert data fusion and Face-Aware Loss for face identity preservation.

## Practical use

Useful as an engineering reference for building or evaluating bilingual (especially Chinese) text-to-image systems, covering data pipeline design, fine-tuning LLM text encoders within diffusion models, multi-reward-model RLHF, and benchmarks for text rendering and Chinese cultural features.

## Evidence and limitations

Performance figures come from team-built benchmarks (Bench-240, a 180-prompt text-rendering benchmark, a 350-prompt Chinese-elements benchmark) and self-reported metrics (including internal Internal-Align/Internal-Aes models), with comparisons against model versions from late 2024 to early 2025 that may not reflect later releases; automated evaluation covered only English prompts, and ELO is based on ~500k pairwise votes as a subjective preference measure. SeedEdit results were validated on 160 images, and all capability claims reflect the official report at the time.

[Source](https://arxiv.org/pdf/2503.07703)
