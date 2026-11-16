# Perception Test: Multimodal Perception Evaluation with Real-World Video

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-10-12

Perception Test evaluates general perception using real-world activity videos, audio, and text across six tasks: object and point tracking, temporal action and sound localisation, and multiple-choice and grounded video question answering. More than 100 participants filmed variations of 37 scripts, producing 11,609 videos averaging 23 seconds, with spatial and temporal annotations. An optional 20% fine-tuning split is provided; the remainder comprises public validation data and a held-out test set evaluated only through a server. Diagnostics cover semantics, physics, temporal memory, and abstraction.

## Practical use

It enables multimodal models to be compared on shared data and tasks and helps identify weaknesses in memory, tracking through occlusion, temporal understanding, and other areas by computational task, situation, and reasoning type.

## Evidence and limitations

The data mainly depict scripted simple games and everyday activities and cannot by themselves establish open-environment or human-level perception. The optional fine-tuning split and external-pretraining assumption also affect comparability. No model rankings are reported, and diversity goals for participants and scenes do not guarantee comprehensive representation.

[Source](https://deepmind.google/blog/measuring-perception-in-ai-models)
