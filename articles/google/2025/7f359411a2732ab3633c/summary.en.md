---
article_id: 7f359411a2732ab3633c
source_content_hash: a3f1ca10cc4eaa95843f5332ecd3affb5225db8fb0665d72c907309e651c1490
source_summary_hash: a53157ba4809d81a5389e2a716d151c3fb07ba88543fce6a4fff182090458f47
generated_at: '2026-11-16T11:21:38+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: In the decoder, we adopt a merged attention mechanism, combining self-
  and cross-attention
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:38+00:00'
  input_hash: 12f2d97ef086df1413228590eed22b0d3900b102e9f7be90c112f18c06158b52
---

# T5Gemma 2: Multimodal and Long-Context Encoder-Decoder Models

The blog introduced T5Gemma 2, based on Gemma 3, which reduces parameters by tying encoder and decoder word embeddings and merging decoder self-attention with cross-attention, with 270M-270M, 1B-1B, and 4B-4B variants. The models support image and text inputs, context windows of up to 128K tokens, and more than 140 languages. Google reported improvements over corresponding baselines on several multimodal, long-context, and general capability evaluations; the release consisted of pretrained checkpoints intended for further post-training by developers.

## Practical use

It offers a model foundation for research into encoder-decoder architectures, image-text tasks, and long-document processing, with parameter-reduction designs that can inform small-model experiments.

## Evidence and limitations

Google did not release post-trained or instruction-tuned checkpoints. The illustrated post-training results used only minimal supervised fine-tuning without reinforcement learning. Pretraining and post-training evaluations used different benchmarks, so scores cannot be compared directly across those plots. Reported capability advantages do not imply superiority on every task, and task-specific post-training was still needed before deployment.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/t5gemma-2)
