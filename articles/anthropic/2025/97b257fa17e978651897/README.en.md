# Persona vectors: Monitoring and controlling character traits in language models

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-01

Anthropic extracts activation patterns called persona vectors representing traits like 'evil', sycophancy, and hallucination from model neural network activations, obtained by comparing activations when the model does and does not exhibit a trait, and validated causally via steering injection. Demonstrated on Qwen 2.5-7B-Instruct and Llama-3.1-8B-Instruct with three applications: monitoring persona drift in deployment or training, preventive steering during training to stop undesirable traits from forming (with almost no MMLU score drop), and flagging training data that induces bad traits, including samples in LMSYS-Chat-1M that both humans and an LLM judge struggled to detect.

## Practical use

Useful for understanding the internal mechanisms of model persona change, and for developers seeking methods to monitor character drift in conversations or training, filter problematic training data, and prevent undesirable traits during training.

## Evidence and limitations

Experiments are research-stage validation based on two open-source models, self-built datasets, and LMSYS-Chat-1M. Retroactive steering reduces model intelligence, and the long-term and cross-model effects of preventive steering are not shown in the blog.

[Source](https://www.anthropic.com/research/persona-vectors)
