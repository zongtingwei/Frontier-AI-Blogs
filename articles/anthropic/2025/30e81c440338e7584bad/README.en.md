# Open-sourcing circuit tracing tools

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-29

Anthropic open-sourced the circuit-tracer tool, which generates attribution graphs partially revealing the internal steps by which language models produce particular outputs, alongside an interactive Neuronpedia interface. Researchers can generate, annotate, and share graphs, and perturb feature values to observe output changes and test hypotheses. The team has used these tools to study multi-step reasoning and multilingual representations in Gemma-2-2b and Llama-3.2-1b, and invites community analysis of more unexplained circuits.

## Practical use

Provides reusable tooling for mechanistic interpretability research, supporting progression from observing attribution relations to feature-intervention experiments and collaborative analysis.

## Evidence and limitations

Attribution graphs only partially reveal internal model processes and are not a complete record of the model's reasoning; the tools apply to supported models, and the article's examples do not show conclusions generalize directly to all language models.

[Source](https://www.anthropic.com/research/open-source-circuit-tracing)
