# Qwen-Image Technical Report

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/82fe794aed120f92f8619e93aa0e6f41470be5adff4a3f0fc1dec3bbae9d8ea6.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-08-04

Qwen-Image is a 20B dual-stream MMDiT image generation foundation model in the Qwen series, using Qwen2.5-VL (7B) as the condition encoder, a compact VAE (54M encoder, 73M decoder, one encoder with dual decoders), and MSRoPE multimodal positional encoding that encodes text along the image diagonal to support resolution scaling and image-text alignment. It trains on billions of image-text pairs in four categories (Nature ~55%, Design ~27%, People ~13%, Synthetic ~5%) with seven-stage progressive filtering and three text-data synthesis strategies, using flow matching with a 256p-to-1328p multi-resolution curriculum, then DPO and GRPO reinforcement learning in post-training. Reported results include DPG 88.32, GenEval 0.91 after RL, LongText-Bench Chinese 0.946, ChineseWord Chinese text rendering accuracy of 58.30 versus Seedream 3.0 (33.05) and GPT Image 1 [High] (36.14), first place on both GEdit-Bench language boards (English Overall 7.56, Chinese 7.52), and third place on AI Arena, roughly 30 Elo behind leading closed-source models.

## Practical use

Provides full technical details on text-rendering training pipelines for large image generation models (data pipeline, curriculum learning, multi-task edit training), the MSRoPE positional encoding design, and DPO/GRPO applied to flow matching models, useful as a reference for image generation R&D and benchmark design.

## Evidence and limitations

Most results are self-reported or based on automatic scoring with models like GPT-4.1; human evaluation covered only about 5,000 prompts and 200+ evaluators. ChineseWord is a self-built benchmark with limited third-party validation, understanding tasks like depth estimation do not beat dedicated discriminative models, and the report omits training data source details and complete licensing information.

[Source](https://arxiv.org/pdf/2508.02324)
