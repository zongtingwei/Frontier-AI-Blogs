# Signs of introspection in large language models

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-29

Anthropic tested Claude models' introspective abilities using a "concept injection" method: after injecting activation vectors with known meanings, models could report detecting an anomalous internal state before mentioning the concept, though Opus 4.1 succeeded only about 20% of the time. Other experiments showed models judged whether prefilled outputs were their own based on prior internal "intent," and could modulate internal representations of concepts on instruction or with incentives. At the time of testing, Opus 4 and 4.1 performed best, and post-training significantly affected introspective performance.

## Practical use

Shows how activation vector injection can compare a model's self-reports against its actual internal states to distinguish genuine introspection from fabricated answers, useful for understanding the experimental design and limits of model transparency research.

## Evidence and limitations

Introspection is highly unreliable and depends on injection strength, with failure in most cases; mechanistic explanations remain speculative and concept vectors' meanings cannot be fully determined. The experiments are artificial scenarios and the results do not prove the models have consciousness.

[Source](https://www.anthropic.com/research/introspection)
