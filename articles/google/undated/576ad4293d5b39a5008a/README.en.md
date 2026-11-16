# RecurrentGemma Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/6c44648742173373e6578f23d8095df01f151e9f55d708eb2fe1150a4289ac13.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 25 February 2025

This report introduces RecurrentGemma, an open-source language model family from Google based on the Griffin recurrent architecture (arXiv:2402.19427), with pretrained and instruction-tuned versions (2B and 9B) supporting English text input/output only. The models use the same training data and pipeline as the Gemma family and were trained on TPUv5e with JAX and ML Pathways. Official evaluations show an average of 44.6 for the 2B model and 56.1 for the 9B model across 18 benchmarks including MMLU, HellaSwag, HumanEval, and GSM8K (e.g., MMLU 5-shot: 38.4 for 2B, 60.5 for 9B). The report states the architecture gives the model lower memory usage than Gemma, faster inference for long-sequence generation, and performance comparable to Gemma at similar scale. On safety, internal red-team testing and benchmarks like RealToxicity, BBQ, and TruthfulQA showed results within internal policy thresholds.

## Practical use

Readers can learn RecurrentGemma's architectural origins, training setup, and specific benchmark scores for comparison with Gemma and similarly sized open-source models. It is a useful reference for scenarios needing low memory and long-sequence inference, and researchers can use it to reproduce or evaluate the model in NLP experiments.

## Evidence and limitations

Benchmark results are Google's self-reported official evaluations, and no numerical comparisons are given for the claimed inference speed and memory advantages; training data details require consulting the Gemma model card. Safety evaluations only indicate compliance with internal policy thresholds rather than independent third-party verification, and the model is the 2024 release version, so capability descriptions do not reflect later updates.

[Source](https://ai.google.dev/gemma/docs/recurrentgemma/model_card)
