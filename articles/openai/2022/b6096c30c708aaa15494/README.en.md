# Evolution through large models

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-06-17

The study proposes Evolution through Large Models (ELM), using a code language model to generate human-like program mutations to improve genetic programming. The main experiments combine ELM with MAP-Elites to generate hundreds of thousands of runnable Python programs producing walking robots in the Sodarace domain, unseen in the model's pretraining, then use these samples to bootstrap training a conditional language model that outputs suitable walking robots for given terrains.

## Practical use

Provides research reference for combining program search, automatically generated samples, and conditional model training when target-domain training data is lacking.

## Evidence and limitations

The summary's main evidence comes from the Sodarace domain, without detailed success rates or cross-domain evaluation; no deployment capability for physical robots is validated.

[Source](https://openai.com/index/evolution-through-large-models)
