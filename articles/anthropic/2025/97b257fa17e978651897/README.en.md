# Persona vectors: Monitoring and controlling character traits in language models

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-01

The research extracts persona vectors representing traits such as maliciousness, sycophancy, and hallucination tendency by comparing internal activations when a model does versus does not exhibit a trait, then tests monitoring, intervention, and training-data screening on two open-source models. Experiments show that post-training steering via negative vectors can reduce undesirable behavior but at some capability cost, while proactively injecting the undesirable vector during training prevents the model from acquiring those tendencies. The vectors' activations are also used to filter training data more likely to elicit specific behaviors.

## Practical use

Offers a researchable technical path for pre-fine-tuning data risk screening, training-time monitoring, and behavioral intervention, suitable for combination with output-level evaluations.

## Evidence and limitations

The main evidence comes from experiments on Qwen 2.5-7B-Instruct and Llama-3.1-8B-Instruct; capability retention was measured mainly via MMLU, so it does not guarantee preservation of all capabilities or real deployment safety.

[Source](https://www.anthropic.com/research/persona-vectors)
