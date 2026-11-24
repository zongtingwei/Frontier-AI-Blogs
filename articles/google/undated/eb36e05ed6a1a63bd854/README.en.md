# CodeGemma Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/6778cb798d11e2782bb8ccd2bd604252d0d75d73ca9abd1bceee391b3742e65e.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 25 February 2025

This is Google DeepMind's official overview page for the Gemma open-model family, whose weights are published so users can download and run them on their own hardware without data going to a server. The family spans main generations (Gemma 1 through Gemma 4) plus task variants (embeddings, safety classification, tool calling) built on specified base generations. Current-generation Gemma 4 includes E2B, E4B (128K context, aimed at mobile/laptop), 12B, 26B A4B (4B active parameters, 256K context), and 31B (256K context); E2B, E4B, and 12B natively support audio input, while 26B A4B and 31B process video frame-by-frame without audio. Earlier versions remain supported: Gemma 3n for on-device use (E2B/E4B, text/image/audio input), Gemma 3 (270M–27B, text or multimodal), Gemma 2 (2B/9B/27B), and Gemma 1 (2B/7B). The page offers selection guidance: beginners should pick the smallest instruction-tuned current-generation model; task-specific users should check variants (EmbeddingGemma, ShieldGemma, FunctionGemma) before fine-tuning a core model; phones/edge devices should use Gemma 3n or Gemma 4 E2B/E4B. Gemma 4 is under Apache 2.0, subject to Gemma terms of use, prohibited-use policy, and intended-use statements.

## Practical use

Useful for quickly comparing the Gemma family's parameter sizes, input/output modalities, context lengths, and target hardware, and for choosing a model by task type (embedding, safety labeling, tool calling, on-device deployment) while confirming licensing and usage-policy requirements.

## Evidence and limitations

The page is a family-level overview listing only specs, platforms, and licensing; it contains no training data, benchmark, or performance details typical of a full model card. Despite the title 'CodeGemma Model Card,' the content is a Gemma family overview with no CodeGemma-specific information, and full details require the linked external model cards and version pages.

[Source](https://ai.google.dev/gemma/docs/codegemma/model_card)
