---
article_id: efb900b213d6d9f166f6
source_content_hash: 09965d8a1dcc76f3cfae5b6587d7e00c3d2aa21b746eb092b6d22d67e0df2d31
source_summary_hash: 890dae725225d5e44c796bbbd2f3fce4ae602c49c31fee0edb07155207277f1f
generated_at: '2026-11-24T06:28:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The 27B model was trained with 14 trillion tokens, the 12B model was
  trained with 12 trillion tokens
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:34+00:00'
  input_hash: 8d0796dd4b7957322888d8c40c5a05a2bf6eef96ba8a38e28a820093f33c6064
---

# Gemma 3 Model Card

Google DeepMind's model card for the Gemma 3 open model family covers five sizes (270M, 1B, 4B, 12B, 27B) in pretrained (PT) and instruction-tuned (IT) variants, with text-and-image input (images normalized to 896x896 and encoded as 256 tokens) and text output. The 4B/12B/27B models support 128K-token context, the 1B and 270M support 32K, and the card claims support for 140+ languages; training data spans web text, code, math, and images with an August 2024 knowledge cutoff, trained on 14T tokens for 27B, 12T for 12B, 4T for 4B, 2T for 1B, and 6T for 270M, using TPUv4p/v5p/v5e hardware with JAX and ML Pathways. Data preprocessing included CSAM filtering, sensitive-data filtering, and filtering by content quality and safety policy. Evaluations cover reasoning and factuality, STEM and code, multilingual, and multimodal benchmarks (IT 27B: GPQA Diamond 42.4, MMLU Pro 67.5, GSM8K 95.9, MMMU 64.9; IT 4B: IFEval 90.2). Safety assessment via red-teaming and independent assurance reviews reportedly showed notable improvements over prior Gemma generations in child safety, content safety, and representation harms with minimal policy violations, though safety evaluations used only English prompts. The card also documents limitations in factual accuracy, commonsense reasoning, and linguistic ambiguity, and states intended uses and prohibited-use policies.

## Practical use

Provides official specifications for choosing and deploying Gemma 3: context lengths, training scale, benchmark scores (PT and IT listed separately), and image input specs per size, useful for picking a variant in resource-constrained settings. Its safety assessment methods and data filtering pipeline can serve as a reference framework for responsible open-model evaluation.

## Evidence and limitations

Benchmark scores are officially self-reported under specific n-shot settings with no third-party replication, and safety evaluations used English prompts only; scores vary widely by size (e.g., the 1B is weak on most benchmarks). The stated training data statistics, performance, and safety conclusions reflect the release time, not current availability, and the models may produce incorrect or outdated facts without guaranteed commonsense reasoning.

[Source](https://ai.google.dev/gemma/docs/core/model_card_3)
