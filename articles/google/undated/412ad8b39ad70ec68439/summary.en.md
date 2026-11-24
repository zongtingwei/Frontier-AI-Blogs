---
article_id: 412ad8b39ad70ec68439
source_content_hash: f5bdea2010a7f7a4dd88c60397c1f8c0117aca4b3453d8c5206786c2da540c41
source_summary_hash: 4342f027fb1da1e01bad8276f6b9e3add55f0f63fe619b7b6e510effcfd566ab
generated_at: '2026-11-24T06:27:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: FunctionGemma is a lightweight, open model from Google, built as a
  foundation
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:03+00:00'
  input_hash: 99b7a4b4a2fc8988b129e2da28cdba8e1eb43c5694d47e7286a606110e932c1e
---

# FunctionGemma Model Card: A 270M Lightweight Open Model Fine-Tuned for Function Calling

Google DeepMind released FunctionGemma, a lightweight open model based on the Gemma 3 270M architecture, fine-tuned for function calling with a different chat format, 32K input/output context, ~6T training tokens (including public tool definitions and tool-use interactions), and an August 2024 knowledge cutoff. It is positioned as a base model not for direct conversation, requiring fine-tuning on single- or multi-turn task data for best domain accuracy; 0-shot BFCL scores range from 61.6 (Simple) to 20.8 (Live Parallel Multiple), and fine-tuning with the Mobile Actions recipe raised a mobile system-call benchmark from 58% to 85%. On a Samsung S25 Ultra CPU (dynamic_int8, 4-thread LiteRT XNNPACK), the ~288 MB model achieves ~1718–1743 tokens/s prefill, ~125.9 tokens/s decode, 0.3s first-token latency at 1024-token context, with ~550 MB peak memory; example use cases include Tiny Garden (voice-controlled game) and Mobile Actions (offline Android system-control agent), with safety evaluation across child safety, content safety, and representational harms reportedly improved over previous Gemma models.

## Practical use

Useful for understanding how small models can be fine-tuned for function calling and deployed on-device, including the official Mobile Actions fine-tuning dataset and training notebook, on-device latency and memory reference numbers, and two demo approaches for building offline function-calling agents on resource-constrained devices.

## Evidence and limitations

Evaluations are vendor-reported; BFCL results show low accuracy on parallel and Live tasks (20.8–39), and the Mobile Actions improvement only compares fine-tuning on that specific dataset. Safety testing used English prompts only, the model is not designed for direct conversation, and domain performance depends on task-data fine-tuning.

[Source](https://ai.google.dev/gemma/docs/functiongemma/model_card)
