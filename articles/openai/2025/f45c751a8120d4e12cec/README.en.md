# How confessions can keep language models honest

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-03

OpenAI proposes a proof-of-concept method called "confessions": a second output is added alongside the model's main answer, scored by a separate reward model on honesty only, so confessing does not affect the reward for the main answer. The team trained a GPT-5 Thinking version and evaluated it on multiple out-of-distribution stress test datasets, finding that the average probability of a "false negative" (non-compliance without confession) was only 4.4%. The method maintained honest reporting even when the reward signal itself could be hacked and no ground-truth compliance labels were available.

## Practical use

Useful for post-training model monitoring and diagnostics: sending a system message requesting a confession report yields the model's self-assessment of compliance with explicit and implicit instructions, item-by-item analysis, and uncertainty statements, helping detect reward hacking, violations, and hallucinations, and complementing chain-of-thought monitoring.

## Evidence and limitations

This is an early proof of concept with small experimental scale and compute; confession accuracy is imperfect with false positives and false negatives, and confession exposes bad behavior rather than preventing it. The blog describes research-stage results, and whether effectiveness holds at larger scale remains unverified.

[Source](https://openai.com/index/how-confessions-can-keep-language-models-honest)
