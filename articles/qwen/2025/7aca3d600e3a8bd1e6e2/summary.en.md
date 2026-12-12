---
article_id: 7aca3d600e3a8bd1e6e2
source_content_hash: f4c47740cbe5c3e3939bb7af90e539d34e38101e33034948610380f9b1453be7
source_summary_hash: b35237a50b1d9120736c04582a3ca8c6159562374ce24c85c3cba7a3d747a456
generated_at: '2026-12-11T03:20:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieves state-of-the-art performance, demonstrating its strong capabilities
  in both image generation and editing
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:21:14+00:00'
  input_hash: 7139a289d679e21322f2dbe5fb86610b69083fedf2205770da469cf60cb93916
---

# Qwen-Image Technical Report

The report introduces Qwen-Image, a ~20B-parameter MMDiT image generation foundation model composed of a Qwen2.5-VL condition encoder, a single-encoder dual-decoder VAE (image decoder fine-tuned from Wan-2.1-VAE with only the decoder trained), and a dual-stream MMDiT diffusion backbone with a proposed MSRoPE positional encoding that treats text as 2D positions concatenated along the image diagonal. Data comprises billions of image-text pairs categorized as Nature (~55%), Design (~27%), People (~13%), and synthetic (~5%), filtered through seven progressive stages, with text-rendering data synthesized via pure rendering, scene composition, and structured templates. Training uses flow matching with a curriculum (256p to 640p to 1328p, non-text to text, coarse to fine) on a Megatron-based Producer-Consumer framework (disabling activation checkpointing cut per-iteration time from 7.5s to 2s while memory rose from 63GB to 71GB), followed by SFT, DPO, and GRPO; editing uses dual encoding (Qwen2.5-VL semantic features plus VAE reconstruction features) with an extended MSRoPE frame dimension. The model scores 0.87 on GenEval (0.91 after RL) and 88.32 on DPG, 58.30 overall accuracy on the self-built ChineseWord benchmark (vs. GPT Image 1 [High] at 36.14 and Seedream 3.0 at 33.05), 0.946 on LongText-Bench Chinese, top GEdit-Bench scores in both languages (7.56/7.52), 4.27 total on ImgEdit, and 15.11 PSNR on GSO novel view synthesis; depth estimation on five datasets approaches but does not surpass specialized models, and it ranks third in the self-built AI Arena human evaluation, about 30 Elo behind Imagen 4 Ultra Preview 0606.

## Practical use

Useful for image generation and editing researchers seeking large-scale training engineering details: the seven-stage data filtering pipeline, text-rendering data synthesis strategies, MSRoPE design, DPO/GRPO formulation for flow matching, and Producer-Consumer distributed training tradeoffs (activation checkpointing memory-speed balance). It also documents the ChineseWord benchmark construction for evaluation reproduction.

## Evidence and limitations

Most scores come from self-built benchmarks (ChineseWord, AI Arena) or GPT-4.1-judged benchmarks, and the AI Arena comparison excluded prompts containing Chinese text; depth estimation used an independent SFT supervised by a DepthPro teacher and did not surpass specialized discriminative models, with novel view synthesis and depth being exploratory applications of the generative framework. Training data scale, compute budget, and detailed hyperparameters are not fully disclosed, and all results are self-reported as of the report's publication (August 2025).

[Source](https://arxiv.org/pdf/2508.02324)
