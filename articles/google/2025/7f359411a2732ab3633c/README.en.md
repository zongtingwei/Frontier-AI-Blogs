# T5Gemma 2: Multimodal and Long-Context Encoder-Decoder Models

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-18

The blog introduced T5Gemma 2, based on Gemma 3, which reduces parameters by tying encoder and decoder word embeddings and merging decoder self-attention with cross-attention, with 270M-270M, 1B-1B, and 4B-4B variants. The models support image and text inputs, context windows of up to 128K tokens, and more than 140 languages. Google reported improvements over corresponding baselines on several multimodal, long-context, and general capability evaluations; the release consisted of pretrained checkpoints intended for further post-training by developers.

## Practical use

It offers a model foundation for research into encoder-decoder architectures, image-text tasks, and long-document processing, with parameter-reduction designs that can inform small-model experiments.

## Evidence and limitations

Google did not release post-trained or instruction-tuned checkpoints. The illustrated post-training results used only minimal supervised fine-tuning without reinforcement learning. Pretraining and post-training evaluations used different benchmarks, so scores cannot be compared directly across those plots. Reported capability advantages do not imply superiority on every task, and task-specific post-training was still needed before deployment.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/t5gemma-2)
