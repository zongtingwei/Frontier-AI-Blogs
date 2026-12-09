# Gemma 1 Model Card: Technical Report for 2B and 7B Open-Weight Text Models

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/79b2b75479b245943613105cde0160c76b853dbbc3c0136557f5e4de816e0335.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 25 February 2025

This report introduces Google's Gemma 1 series: lightweight, text-to-text, decoder-only LLMs built on Gemini-family technology, released as open-weight pretrained (PT) and instruction-tuned (IT) variants for tasks like QA, summarization, and reasoning. Training used ~6 trillion tokens, mainly English web text, code, and math, filtered for CSAM, sensitive personal information, quality, and safety, on TPUv5e hardware with JAX and ML Pathways under a single-controller setup. Benchmark results include MMLU (5-shot) of 42.3 and 64.3 for the 2B and 7B PT models, GSM8K (maj@1) of 17.7 and 46.4, HumanEval pass@1 of 22.0 and 32.3, and average scores of 44.9 and 56.4; safety evaluations covered content safety, representational harms (BBQ, Winogender, Winobias), memorization, and large-scale risks such as CBRN, with Gemma 1.0 and 1.1 IT figures on RealToxicity, TruthfulQA, and BBQ also reported.

## Practical use

Useful as a reference for Gemma 1's per-size training data composition, data cleaning, hardware and software stack, and specific capability and safety benchmark numbers when comparing or selecting models.

## Evidence and limitations

The report contains official self-reported results as of its writing, not the models' current state; benchmark values depend on specific shot settings and datasets and do not equal real-world performance. Safety evaluation details (human assessment and internal red-teaming) are incomplete despite claimed compliance with internal policy thresholds; training data is mostly English with multilingual capability not detailed, and the report acknowledges possible factual errors, outdated content, and weaknesses in open-ended complex tasks and commonsense reasoning.

[Source](https://ai.google.dev/gemma/docs/core/model_card)
