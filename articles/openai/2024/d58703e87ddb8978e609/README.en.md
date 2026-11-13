# Extracting Concepts from GPT-4

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-06-06

OpenAI describes a more scalable sparse autoencoder approach that decomposes a language model's dense, mixed internal activations into sparse features, and trained autoencoders with 16 million features on GPT-4. The company reports smoother, more predictable scaling and introduces new metrics for evaluating feature quality. It also released the paper, code, a GPT-2 small autoencoder, and feature visualizations for researchers to inspect what concepts these features may correspond to.

## Practical use

Provides methods and resources for studying large-model internal representations, training large-scale sparse autoencoders, and examining feature activation samples.

## Evidence and limitations

Many features remain hard to interpret and there is no reliable validation of explanation correctness; model performance is notably degraded after autoencoder reconstruction, and single-feature decomposition cannot yet explain the full computation or demonstrate improved safety.

[Source](https://openai.com/index/extracting-concepts-from-gpt-4)
