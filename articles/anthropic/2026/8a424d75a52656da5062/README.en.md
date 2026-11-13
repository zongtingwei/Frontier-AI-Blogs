# Teaching AI to build scientific models

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-06

Using the Hodgkin–Huxley neuron model as an example, the article breaks scientific modeling into building, constraining parameters, and explaining, stressing that fitting data is not the same as understanding mechanisms. It describes using simulation-based inference to obtain parameter distributions and an approach where LLM agents generate, test, and revise candidate models, advocating keeping a set of models compatible with the data. Comparing these models' shared features, disagreements, and rejected alternatives helps identify evidence-supported mechanisms, express uncertainty, and point to follow-up experiments.

## Practical use

Provides a reference for scientific modeling workflows: simultaneously recording parameter uncertainty, alternative models, and exclusion rationale, and using disagreements between model predictions to design more discriminating experiments.

## Evidence and limitations

The article mainly discusses methods and research directions; automatic model-building systems have mostly been used to rediscover known models, evidence on problems with unknown answers remains thin, and there is no clear unified metric for scientific understanding.

[Source](https://www.anthropic.com/research/teaching-ai-to-build-scientific-models)
