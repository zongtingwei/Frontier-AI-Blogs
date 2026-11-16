---
article_id: 412ad8b39ad70ec68439
source_content_hash: 181a0699bf901aa0047bce85022793cac5f01743c483c9f5e586df3b3fea1ec3
source_summary_hash: 94fca7f6ca254360794ca4716d0e2a0652f19d4472324a18c9d0e9b1c7e87bd4
generated_at: '2026-11-16T15:52:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Built on the Gemma 3 270M model and with the same research
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:36+00:00'
  input_hash: 84ab0f9a645d7500438f760c5358735ba1f24d1879b1ec9848b59bda937c7f58
---

# FunctionGemma Model Card

FunctionGemma is a lightweight open model built on the Gemma 3 270M architecture, trained specifically for function calling. It is not intended for direct conversation; Google positions it as a fine-tuning base that should be tuned on single- or multi-turn task data to reach best accuracy in a specific domain, with 32K token input and output contexts. Training used 6T tokens (including public tool definitions and tool-use interactions), a knowledge cutoff of August 2024, TPUs with JAX and ML Pathways. Benchmarks include 0-shot BFCL scores of 61.6 on Simple, 39 on Parallel, and 73.7 on Irrelevance; after fine-tuning on the Mobile Actions dataset, mobile system-call accuracy rose from a base of 58% to 85%. On-device evaluation used a Samsung S25 Ultra CPU (LiteRT XNNPACK, 4 threads, dynamic_int8 quantization): roughly 288 MB model size, ~550 MB peak memory, and ~126 tokens/sec decode for the Mobile Actions and Tiny Garden use cases. Safety evaluations cover child safety, content safety, and representational harms, with improvements over earlier Gemma models.

## Practical use

Useful for developers deploying small function-calling models in resource-constrained settings such as laptops, desktops, or self-hosted cloud; the Mobile Actions fine-tuning recipe and on-device latency/memory figures help assess the feasibility of offline on-device agent solutions.

## Evidence and limitations

The base model's function-calling ability is limited (some BFCL Live items below 37), so domain-specific fine-tuning is required; safety evaluations used only English prompts without safety filters. On-device performance data comes from a single device (Samsung S25 Ultra) and one quantization scheme, and the model is not a knowledge base and may produce incorrect or outdated information.

[Source](https://ai.google.dev/gemma/docs/functiongemma/model_card)
