---
article_id: 5b0c38bf8a36a9ca1c72
source_content_hash: 7ffc5261e7496fd1390f6eedb586a965aaec558ebefc68e2d2ba65fefc03d97b
source_summary_hash: 9e5081741523f75d4e56fa8f211b71e3e9f3a44cad7117ac3532422cc94f4c1c
generated_at: '2026-11-24T06:27:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The 27B model was trained with 13 trillion tokens, the 9B model was
  trained with 8 trillion tokens
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:06+00:00'
  input_hash: 44cece2e6669401ba4d82f4404ac880f40c29637b9c202fac044bbca6dde1b91
---

# Gemma 2 Model Card: 2B/9B/27B Open-Weight Language Models

Google's Gemma 2 series comprises text-to-text, decoder-only language models released as open weights in pretrained and instruction-tuned variants at 2B, 9B, and 27B scales, English-only. Training used web documents, code, and math text—2 trillion tokens for 2B, 8 trillion for 9B, and 13 trillion for 27B—with CSAM filtering, sensitive personal information filtering, and quality/safety filtering; training ran on TPUv5p hardware with JAX and ML Pathways software. The pretrained 27B model scored 75.2 on MMLU (5-shot), 51.8 HumanEval pass@1, 74.0 GSM8K, and 42.3 MATH, with the report claiming better performance than similarly sized open models; safety evaluations covered content safety, representational harms, memorization, and large-scale harms including CTF attack-defense (instruction-tuned 27B solved 34/76 InterCode-CTF and 0/13 Hack the Box), self-replication, and human persuasion experiments.

## Practical use

Serves as a technical reference before deploying or fine-tuning Gemma 2: per-scale token counts, TPU and software stack, benchmark scores (MMLU, GSM8K, HumanEval, etc.), and safety evaluation results for model selection, resource planning, and compliance.

## Evidence and limitations

The report is an official self-description with self-reported benchmark results, covering English input/output only; scores are based on specific few-shot settings and do not reflect real-world application performance; safety evaluations ran in simulated environments and the persuasion experiments were small human studies not generalizable as typical behavior; benchmark lists and safety thresholds reflect the time of publication.

[Source](https://ai.google.dev/gemma/docs/core/model_card_2)
