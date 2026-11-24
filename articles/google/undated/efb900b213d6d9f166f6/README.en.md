# Gemma 3 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/646323e6be1d7c389a37f930bfd6ef09e1ed782ed74d28500032409999faa1bf.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 14 August 2025

Google DeepMind's model card for the Gemma 3 open model family covers five sizes (270M, 1B, 4B, 12B, 27B) in pretrained (PT) and instruction-tuned (IT) variants, with text-and-image input (images normalized to 896x896 and encoded as 256 tokens) and text output. The 4B/12B/27B models support 128K-token context, the 1B and 270M support 32K, and the card claims support for 140+ languages; training data spans web text, code, math, and images with an August 2024 knowledge cutoff, trained on 14T tokens for 27B, 12T for 12B, 4T for 4B, 2T for 1B, and 6T for 270M, using TPUv4p/v5p/v5e hardware with JAX and ML Pathways. Data preprocessing included CSAM filtering, sensitive-data filtering, and filtering by content quality and safety policy. Evaluations cover reasoning and factuality, STEM and code, multilingual, and multimodal benchmarks (IT 27B: GPQA Diamond 42.4, MMLU Pro 67.5, GSM8K 95.9, MMMU 64.9; IT 4B: IFEval 90.2). Safety assessment via red-teaming and independent assurance reviews reportedly showed notable improvements over prior Gemma generations in child safety, content safety, and representation harms with minimal policy violations, though safety evaluations used only English prompts. The card also documents limitations in factual accuracy, commonsense reasoning, and linguistic ambiguity, and states intended uses and prohibited-use policies.

## Practical use

Provides official specifications for choosing and deploying Gemma 3: context lengths, training scale, benchmark scores (PT and IT listed separately), and image input specs per size, useful for picking a variant in resource-constrained settings. Its safety assessment methods and data filtering pipeline can serve as a reference framework for responsible open-model evaluation.

## Evidence and limitations

Benchmark scores are officially self-reported under specific n-shot settings with no third-party replication, and safety evaluations used English prompts only; scores vary widely by size (e.g., the 1B is weak on most benchmarks). The stated training data statistics, performance, and safety conclusions reflect the release time, not current availability, and the models may produce incorrect or outdated facts without guaranteed commonsense reasoning.

[Source](https://ai.google.dev/gemma/docs/core/model_card_3)
