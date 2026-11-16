---
article_id: 576ad4293d5b39a5008a
source_content_hash: 22f4ebf437feeca349454360f35c1b8d8ac380fc014fd5bb7b40a4037339d849
source_summary_hash: b41b5d33d40b6acd6b5f410fdeed5156d7b643fa79793ae5f751d83e0c194ead
generated_at: '2026-11-16T15:51:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: RecurrentGemma requires less memory than Gemma and achieves faster
  inference when generating long sequences.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: 21e059a00d569869bdd84a8d71d96453c65fb9ae4564aafeca8c97df369e9b5a
---

# RecurrentGemma Model Card

This report introduces RecurrentGemma, an open-source language model family from Google based on the Griffin recurrent architecture (arXiv:2402.19427), with pretrained and instruction-tuned versions (2B and 9B) supporting English text input/output only. The models use the same training data and pipeline as the Gemma family and were trained on TPUv5e with JAX and ML Pathways. Official evaluations show an average of 44.6 for the 2B model and 56.1 for the 9B model across 18 benchmarks including MMLU, HellaSwag, HumanEval, and GSM8K (e.g., MMLU 5-shot: 38.4 for 2B, 60.5 for 9B). The report states the architecture gives the model lower memory usage than Gemma, faster inference for long-sequence generation, and performance comparable to Gemma at similar scale. On safety, internal red-team testing and benchmarks like RealToxicity, BBQ, and TruthfulQA showed results within internal policy thresholds.

## Practical use

Readers can learn RecurrentGemma's architectural origins, training setup, and specific benchmark scores for comparison with Gemma and similarly sized open-source models. It is a useful reference for scenarios needing low memory and long-sequence inference, and researchers can use it to reproduce or evaluate the model in NLP experiments.

## Evidence and limitations

Benchmark results are Google's self-reported official evaluations, and no numerical comparisons are given for the claimed inference speed and memory advantages; training data details require consulting the Gemma model card. Safety evaluations only indicate compliance with internal policy thresholds rather than independent third-party verification, and the model is the 2024 release version, so capability descriptions do not reflect later updates.

[Source](https://ai.google.dev/gemma/docs/recurrentgemma/model_card)
