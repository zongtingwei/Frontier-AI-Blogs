# Tracing the thoughts of a large language model

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-27

The article presents a method linking interpretable features into computational circuits, applied to Claude 3.5 Haiku on simple tasks studying cross-language concept sharing, rhyme planning, multi-step reasoning, hallucinations, and jailbreaks. By tracing and intervening on internal features, researchers observed the model planning parts of its output in advance, and that verbal explanations sometimes do not faithfully reflect internal computation. The authors treat these results as a proof of concept for auditing model mechanisms while acknowledging the method captures only part of the computation and circuit explanations remain labor-intensive.

## Practical use

Offers concrete cases of the gap between output text and internal computation, and a reference for model auditing and mechanistic research, showing how feature interventions can test parts of computational pathways.

## Evidence and limitations

Evidence mainly comes from one specific model and short tasks and cannot be generalized to all models' full thought mechanisms; the tools may produce artifacts and cannot yet reliably explain long complex reasoning or guarantee alignment.

[Source](https://www.anthropic.com/research/tracing-thoughts-language-model)
