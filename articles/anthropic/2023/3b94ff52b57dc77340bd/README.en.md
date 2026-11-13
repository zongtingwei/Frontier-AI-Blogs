# Towards measuring the representation of subjective global opinions in language models

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-06-29

The authors built GlobalOpinionQA from cross-national surveys and defined metrics comparing model answers to human answers by country. Experiments on a model trained with Constitutional AI found that its default answers align more with opinions from the US and some European and South American countries. Prompting for a specific country's perspective shifts answers but can introduce harmful cultural stereotypes, and translating questions into a target language does not necessarily make answers closest to that language's speakers.

## Practical use

Provides a reusable dataset and evaluation approach for probing a model's default value orientation, country-perspective prompting, and multilingual outputs.

## Evidence and limitations

The abstract reports experiments on only one model; similarity to survey answers does not imply full representation of a country's population and cannot directly measure correctness or fairness of opinions.

[Source](https://www.anthropic.com/research/towards-measuring-the-representation-of-subjective-global-opinions-in-language-models)
