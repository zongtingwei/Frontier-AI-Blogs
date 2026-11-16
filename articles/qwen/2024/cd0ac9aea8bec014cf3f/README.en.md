# Qwen2.5-Turbo: Extending Context Length to 1M Tokens

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-11-15

The blog introduces Qwen2.5-Turbo, extending context length from 128K to 1M tokens (about one million English words or 1.5 million Chinese characters), achieving 100% accuracy on the 1M Passkey Retrieval task and scoring 93.1 on RULER, surpassing GPT-4's 91.6. With sparse attention, time to first token for 1M-token inputs dropped from 4.9 minutes to 68 seconds, a 4.3x speedup; pricing stayed at ¥0.3 per 1M tokens. It was available at the time via Alibaba Cloud API and HuggingFace/ModelScope demos.

## Practical use

Useful for learning the long-context performance metrics and inference optimization data of this version, and the OpenAI-compatible API calling method; demo examples illustrate applications like long-novel summarization and repository-level code assistance.

## Evidence and limitations

Performance figures are self-reported; the official team acknowledges the model remained unstable on real-world long-sequence tasks and that inference costs limited larger model use; pricing and availability reflect information at release time, not current status.

[Source](https://qwenlm.github.io/blog/qwen2.5-turbo)
