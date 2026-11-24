---
article_id: eb36e05ed6a1a63bd854
source_content_hash: 2c0cdc24405c9dfb36b59ce4557f99dd7a8e183c75eb54ab5611b573897cfc43
source_summary_hash: d4e36094f1fa08d68da4501c521916fa1ae1c03bfccd3d5a16fd0b875fa572c3
generated_at: '2026-11-24T06:26:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the weights are published, so you download them and run them on your
  own hardware
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:05+00:00'
  input_hash: a01f71ad4e7fda4cd854fd595631404835d4e10d634f81488759348ade6b2b75
---

# CodeGemma Model Card

This is Google DeepMind's official overview page for the Gemma open-model family, whose weights are published so users can download and run them on their own hardware without data going to a server. The family spans main generations (Gemma 1 through Gemma 4) plus task variants (embeddings, safety classification, tool calling) built on specified base generations. Current-generation Gemma 4 includes E2B, E4B (128K context, aimed at mobile/laptop), 12B, 26B A4B (4B active parameters, 256K context), and 31B (256K context); E2B, E4B, and 12B natively support audio input, while 26B A4B and 31B process video frame-by-frame without audio. Earlier versions remain supported: Gemma 3n for on-device use (E2B/E4B, text/image/audio input), Gemma 3 (270M–27B, text or multimodal), Gemma 2 (2B/9B/27B), and Gemma 1 (2B/7B). The page offers selection guidance: beginners should pick the smallest instruction-tuned current-generation model; task-specific users should check variants (EmbeddingGemma, ShieldGemma, FunctionGemma) before fine-tuning a core model; phones/edge devices should use Gemma 3n or Gemma 4 E2B/E4B. Gemma 4 is under Apache 2.0, subject to Gemma terms of use, prohibited-use policy, and intended-use statements.

## Practical use

Useful for quickly comparing the Gemma family's parameter sizes, input/output modalities, context lengths, and target hardware, and for choosing a model by task type (embedding, safety labeling, tool calling, on-device deployment) while confirming licensing and usage-policy requirements.

## Evidence and limitations

The page is a family-level overview listing only specs, platforms, and licensing; it contains no training data, benchmark, or performance details typical of a full model card. Despite the title 'CodeGemma Model Card,' the content is a Gemma family overview with no CodeGemma-specific information, and full details require the linked external model cards and version pages.

[Source](https://ai.google.dev/gemma/docs/codegemma/model_card)
