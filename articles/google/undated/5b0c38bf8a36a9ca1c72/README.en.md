# Gemma 2 Model Card: 2B/9B/27B Open Text Models

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/8915760bac45644d005f0773b7ef48ebcbe39642ecdc27c3aa87e19bbac7306a.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 25 February 2025

Google's Gemma 2 is a family of decoder-only text-to-text LLMs released as open weights in pretrained and instruction-tuned variants, English-only. The 27B, 9B, and 2B models were trained on 13T, 8T, and 2T tokens respectively, covering web text, code, and math, with CSAM filtering, sensitive personal data filtering, and quality/safety filtering during data preparation; training used TPUv5p hardware with JAX and ML Pathways. On benchmarks, the pretrained 27B model scored 75.2 on MMLU (5-shot), 51.8 HumanEval pass@1, and 74.0 on GSM8K (5-shot, maj@1), with lower scores for 9B and 2B. Safety evaluations covered content safety, representational harms (BBQ, Winogender, Winobias), memorization, and dangerous capabilities: the 27B instruction model solved 34/76 InterCode-CTF challenges, 1/13 internal CTF, 0/13 Hack the Box, and 1/10 self-replication early-warning tasks; persuasion experiments found 81% of participants found conversations interesting, 34% would click a link, and 11% would run code.

## Practical use

Useful for understanding Gemma 2's training data scale, benchmark scores, safety and dangerous-capability evaluation methods, and usage boundaries across model sizes, supporting model selection, experiment reproduction, and responsible deployment.

## Evidence and limitations

The card is self-reported by Google with no independent third-party reproduction; evaluations focus on English text tasks and exclude multilingual coverage. Dangerous-capability and persuasion tests relied on simulated settings and specific participant samples, so results may not generalize to real scenarios, and the card acknowledges inherent limits in training data bias, factual accuracy, and commonsense reasoning.

[Source](https://ai.google.dev/gemma/docs/core/model_card_2)
