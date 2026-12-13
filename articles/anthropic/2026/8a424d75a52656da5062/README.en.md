# Teaching AI to Build Scientific Models

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-06

Using the Hodgkin-Huxley neuron model as an example, the blog divides scientific modeling into three steps: construction, constraint, and interpretation, and discusses AI's role in each. The constraint step can use simulation-based inference (SBI) to return parameter distributions rather than a single fit; the construction step can use LLM agents to generate multiple candidate models and a model distribution; the interpretation step is hardest to delegate to AI, relying on model distributions to judge which features are constrained by data and which remain contested.

## Practical use

Helps readers understand why a single best-fit model is insufficient for scientific insight, and the appropriate uses and limits of SBI and LLM-driven modeling agents; useful for designing AI-assisted scientific modeling workflows.

## Evidence and limitations

The methods presented are largely conceptual reviews with literature citations. The author acknowledges that existing systems have mostly been tested only on rediscovering known models, with little evidence of effectiveness on problems without known answers, and there is no agreed metric for the 'understanding' goal of the interpretation step.

[Source](https://www.anthropic.com/research/teaching-ai-to-build-scientific-models)
