# WebGPT: Improving the factual accuracy of language models through web browsing

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-12-16

WebGPT is a prototype that fine-tunes GPT-3 to use a text-based browser to search, visit web pages, and collect citations, combining human demonstrations with preference-based reward optimization for answers. OpenAI reported that in ELI5 question evaluations the best model was preferred over human demonstration answers 56% of the time, with similar factual accuracy; the model outperformed GPT-3 on TruthfulQA but still trailed humans, and unfamiliar questions and unreliable sources remained challenges.

## Practical use

Provides a research reference for building retrieval- and citation-based QA systems and designing verifiable human feedback pipelines.

## Evidence and limitations

Preference rates do not equal factual correctness, and in-distribution performance may not transfer to unfamiliar scenarios. Citations may come from unreliable or selectively chosen sources and can make wrong answers seem more authoritative.

[Source](https://openai.com/index/webgpt)
