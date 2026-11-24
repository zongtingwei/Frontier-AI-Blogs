# Gemma 2 Model Card: 2B/9B/27B Open-Weight Language Models

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/b39559fd41a80b32b5daa090445b9cef8706d449fc05b1447282c3f047e1eb04.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 25 February 2025

Google's Gemma 2 series comprises text-to-text, decoder-only language models released as open weights in pretrained and instruction-tuned variants at 2B, 9B, and 27B scales, English-only. Training used web documents, code, and math text—2 trillion tokens for 2B, 8 trillion for 9B, and 13 trillion for 27B—with CSAM filtering, sensitive personal information filtering, and quality/safety filtering; training ran on TPUv5p hardware with JAX and ML Pathways software. The pretrained 27B model scored 75.2 on MMLU (5-shot), 51.8 HumanEval pass@1, 74.0 GSM8K, and 42.3 MATH, with the report claiming better performance than similarly sized open models; safety evaluations covered content safety, representational harms, memorization, and large-scale harms including CTF attack-defense (instruction-tuned 27B solved 34/76 InterCode-CTF and 0/13 Hack the Box), self-replication, and human persuasion experiments.

## Practical use

Serves as a technical reference before deploying or fine-tuning Gemma 2: per-scale token counts, TPU and software stack, benchmark scores (MMLU, GSM8K, HumanEval, etc.), and safety evaluation results for model selection, resource planning, and compliance.

## Evidence and limitations

The report is an official self-description with self-reported benchmark results, covering English input/output only; scores are based on specific few-shot settings and do not reflect real-world application performance; safety evaluations ran in simulated environments and the persuasion experiments were small human studies not generalizable as typical behavior; benchmark lists and safety thresholds reflect the time of publication.

[Source](https://ai.google.dev/gemma/docs/core/model_card_2)
