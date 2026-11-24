# RecurrentGemma Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/0123dcc485a8272f7d6e5a955688fbe55d93d046ea9400e7de614ff4d5113bd5.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 25 February 2025

Google's RecurrentGemma is an open-source language model family built on a novel recurrent (Griffin-type, arXiv:2402.19427) architecture, with pretrained and instruction-tuned variants for English text-to-text tasks such as QA, summarization, and reasoning. Because of the recurrent design, it reportedly requires less memory than Gemma and achieves faster inference on long-sequence generation; training followed the Gemma data pipeline on TPUv5e using JAX and ML Pathways. Benchmarks include MMLU, HellaSwag, HumanEval, and GSM8K: the 2B model scores 38.4 on MMLU (5-shot) and 13.4 on GSM8K (maj@1), the 9B model 60.5 and 42.6, with averages of 44.6 and 56.1. Safety evaluations covered content safety, representational harms (WinoBias, BBQ), memorization, CBRN risks, and internal red-teaming, reported as meeting internal policy thresholds; RealToxicity average was 9.8 for 2B and 10.3 for 9B. Known limitations include training-data bias, factual accuracy, and commonsense reasoning, and training data was filtered for PII.

## Practical use

Useful for understanding RecurrentGemma's architecture, exact benchmark scores per size, training setup, and safety evaluation methods; it enables comparing the 2B vs 9B versions' capabilities and memory/inference-speed advantages when choosing an open model for text generation or reproduction studies.

## Evidence and limitations

Benchmarks are officially self-reported at release and cover English text tasks only, with no Chinese capability data; training data details require the Gemma model card rather than this one, scores may not hold in real applications, and safety results only reflect meeting internal thresholds.

[Source](https://ai.google.dev/gemma/docs/recurrentgemma/model_card)
