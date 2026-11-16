---
article_id: bd0d7e7c23da9d53f7b1
source_content_hash: 1ba510b6d4bf60bde7bc6dccbdd8b08ab56d09cc98c4243a8801ca49d569c835
source_summary_hash: 8903483ca81d29e41b72a9bf2c1aaa1416ce45d579d270015a2e55f1446840d6
generated_at: '2026-11-16T11:21:29+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Gemma 3 comes in a range of sizes (1B, 4B, 12B and 27B)
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:29+00:00'
  input_hash: 4485514d64db253ddf9bd74db80dcfbb643c5db18d0afbb16ed848bbd2242469
---

# Gemma 3 open models: multimodality, long context and image safety checking

The blog introduced the Gemma 3 open model family in 1B, 4B, 12B and 27B sizes, describing image, text and short-video understanding, a 128k context window, function calling, structured output and official quantized versions. Google reported that it surpassed some larger models in preliminary human preference evaluations on LMArena, with out-of-the-box support for over 35 languages and pretrained support for over 140; it also introduced ShieldGemma 2, a 4B image safety checker labeling dangerous, sexually explicit and violent content.

## Practical use

A reference for selecting open models according to hardware constraints, planning multilingual or multimodal applications, and incorporating image safety classification, with pointers to fine-tuning tools and deployment options.

## Evidence and limitations

The ranking reflects preliminary human preference evaluations, not performance on every task. The prose states that the 27B model needs only one GPU, while the supplied image alternative text says eight GPUs, an internal inconsistency. The article does not specify capability boundaries for each model size, and its safety conclusions are limited to the evaluations Google describes.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-3)
