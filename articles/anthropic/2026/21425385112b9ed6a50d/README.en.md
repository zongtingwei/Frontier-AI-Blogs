# A “Diff” Tool for AI: Finding Behavioral Differences Between Model Architectures

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-13

The Anthropic Fellows research team developed a diffing feature crosscoder (DFC) that separates features shared by two models from those unique to each, then suppresses or amplifies features to verify their effects on outputs. The team found features affecting political censorship and pro-government language in Qwen3-8B and DeepSeek-R1-0528-Qwen3-8B, a feature in Llama-3.1-8B-Instruct that prompted claims of US superiority when amplified, and features affecting copyright-related refusals in GPT-OSS-20B.

## Practical use

Safety auditors can use DFC to screen for behavioral differences that existing evaluations may miss, then use feature interventions to identify differences requiring closer inspection. The method can also inform behavioral monitoring before and after model updates.

## Evidence and limitations

The research compared only specific open-weight models and has not been validated on frontier models. A single comparison can yield thousands of candidate features, only a few of which may involve substantive risks, and feature interventions cannot determine whether a behavior results from deliberate training or indirect effects of training data.

[Source](https://www.anthropic.com/research/diff-tool)
