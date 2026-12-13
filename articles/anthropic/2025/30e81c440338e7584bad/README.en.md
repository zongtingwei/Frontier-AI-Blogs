# Open-sourcing circuit tracing tools

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-29

Anthropic has open-sourced the circuit tracing methods used in its interpretability research for generating attribution graphs, which partially reveal the internal steps a model took to produce a given output. The released library supports generating attribution graphs on popular open-weight models, and a Neuronpedia frontend allows interactive browsing, annotation, sharing, and editing feature values to test hypotheses. The project was led by participants in Anthropic's Fellows program in collaboration with Decode Research, and the team has used it to study multi-step reasoning and multilingual representations in Gemma-2-2b and Llama-3.2-1b.

## Practical use

Researchers can generate attribution graphs to trace circuits on supported models, visualize and share results via the interactive frontend, and test hypotheses about internal model behavior by modifying feature values; a demo notebook shows concrete usage.

## Evidence and limitations

Attribution graphs only partially reveal a model's internal steps and are not complete explanations. The tools and the Gemma-2-2b and Llama-3.2-1b examples reflect the state at publication, with coverage determined by what the open-source library supports.

[Source](https://www.anthropic.com/research/open-source-circuit-tracing)
