# Extracting concepts from GPT-4

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-06-06

OpenAI improved sparse autoencoder methods that decompose a language model's dense neural activations into sparse "features," training autoencoders of various sizes on GPT-2 small and GPT-4, with 16 million features extracted from GPT-4. Some features can be manually interpreted by examining the documents where they activate. The team reports the new method scales smoothly and predictably and outperforms prior techniques, and they released a paper, code, and a feature visualization tool.

## Practical use

Readers can access the official paper, open-source code, and feature visualization pages to learn the training recipe for large-scale sparse autoencoders, feature quality evaluation metrics, and browse real examples of GPT-2 and GPT-4 features.

## Evidence and limitations

Many features remain hard to interpret, with some showing no clear pattern or spurious activations, and there is no method to validate interpretations; after autoencoder reconstruction, GPT-4 performs roughly like a model trained with 10x less compute, and not all behavior is covered. The team says fully covering frontier model concepts may require scaling to billions or trillions of features, and features are only one step toward explaining models—their downstream use mechanisms still need research.

[Source](https://openai.com/index/extracting-concepts-from-gpt-4)
