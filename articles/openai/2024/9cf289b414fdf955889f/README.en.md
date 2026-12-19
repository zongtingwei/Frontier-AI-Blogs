# Deliberative Alignment: Reasoning Enables Safer Language Models

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-12-20

OpenAI describes deliberative alignment, a training method for its o-series models in which the model directly learns human-written safety specification text and, at inference, reasons via chain-of-thought that cites relevant safety policies before answering. Training starts from a helpfulness-only base model, then uses automatically generated policy-citing chain-of-thought data for SFT, followed by reinforcement learning with a reward model that can access safety policies, with no human-labeled CoT or answers needed. OpenAI reports that o1 outperforms GPT-4o, Claude 3.5 Sonnet, and Gemini 1.5 Pro on internal and external safety benchmarks such as StrongREJECT and XSTest, improving both on reducing harmful responses and avoiding over-refusal.

## Practical use

Useful as a reference for a safety alignment pipeline that needs no human-labeled CoT: direct instruction from specification text, data construction via inserting then removing a system prompt, and the two stages of SFT plus policy-aware reward model RL—relevant when designing specification-based reasoning safety training.

## Evidence and limitations

Results are based on OpenAI's own internal and external benchmark evaluations and illustrative examples at publication time, i.e., self-reported by the model provider; generalization to out-of-distribution scenarios comes from the reported evaluations, with no independent verification of real-world deployment effectiveness or long-term robustness.

[Source](https://openai.com/index/deliberative-alignment)
