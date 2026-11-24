---
article_id: 576ad4293d5b39a5008a
source_content_hash: e24220a551a791152ba238eebd9c22fd799f58e775ae3ee73ae9602f6f5fde17
source_summary_hash: e012aa8928d7dd63982678d0a7c3d6ad933e09dc1f656cddff8e61e776ee3ba0
generated_at: '2026-11-24T06:27:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: requires less memory than Gemma and achieves faster inference when
  generating long sequences
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:08+00:00'
  input_hash: a9bbe1a0c5410622e53aefe7f56d912f6e0a53bff5ce3c4d0208ca4d8a9a435f
---

# RecurrentGemma Model Card

Google's RecurrentGemma is an open-source language model family built on a novel recurrent (Griffin-type, arXiv:2402.19427) architecture, with pretrained and instruction-tuned variants for English text-to-text tasks such as QA, summarization, and reasoning. Because of the recurrent design, it reportedly requires less memory than Gemma and achieves faster inference on long-sequence generation; training followed the Gemma data pipeline on TPUv5e using JAX and ML Pathways. Benchmarks include MMLU, HellaSwag, HumanEval, and GSM8K: the 2B model scores 38.4 on MMLU (5-shot) and 13.4 on GSM8K (maj@1), the 9B model 60.5 and 42.6, with averages of 44.6 and 56.1. Safety evaluations covered content safety, representational harms (WinoBias, BBQ), memorization, CBRN risks, and internal red-teaming, reported as meeting internal policy thresholds; RealToxicity average was 9.8 for 2B and 10.3 for 9B. Known limitations include training-data bias, factual accuracy, and commonsense reasoning, and training data was filtered for PII.

## Practical use

Useful for understanding RecurrentGemma's architecture, exact benchmark scores per size, training setup, and safety evaluation methods; it enables comparing the 2B vs 9B versions' capabilities and memory/inference-speed advantages when choosing an open model for text generation or reproduction studies.

## Evidence and limitations

Benchmarks are officially self-reported at release and cover English text tasks only, with no Chinese capability data; training data details require the Gemma model card rather than this one, scores may not hold in real applications, and safety results only reflect meeting internal thresholds.

[Source](https://ai.google.dev/gemma/docs/recurrentgemma/model_card)
