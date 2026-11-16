# Qwen-Scope: Decoding Intelligence, Unleashing Potential

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-30

Qwen-Scope is an official sparse autoencoder (SAE) interpretability toolkit for the Qwen3 and Qwen3.5 series, covering 7 large models (dense and MoE). The team released 14 sets of SAE weights, each trained on 0.5B pretraining tokens, with SAE widths from 32K to 128K. Four applications are shown: controlling outputs at inference via feature activation (language, entities, style); text classification (e.g., toxic text) with few seed examples plus targeted data synthesis from inactive features, with a reported ~15x gain in training data efficiency; designing SFT losses or RL sampling strategies targeting anomalous features like code-switching and repetition; and using feature coverage analysis to detect benchmark redundancy.

## Practical use

Useful for understanding internal feature representations of Qwen models and as a reference for feature-guided data synthesis, targeted fine-tuning, and benchmark dataset selection. The open-source SAE weights are available on Hugging Face and ModelScope.

## Evidence and limitations

The efficiency gain (~15x) and classification results are company-reported, with experimental details deferred to the technical report. SAEs were trained on only 0.5B tokens per model, limiting feature coverage, and results may not generalize beyond the Qwen3 and Qwen3.5 series.

[Source](https://qwen.ai/blog?id=qwen-scope)
