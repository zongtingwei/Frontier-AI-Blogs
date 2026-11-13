# Signs of introspection in large language models

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-29

The research injects known concepts into models' internal activations and compares self-reports against internal states, finding that some Claude models can detect anomalies before a concept is mentioned and can judge whether output matches their prior intentions based on earlier activations. Experiments also show instructions and incentives can modulate internal representations of the relevant concepts; however, even under the best injection setup, Opus 4.1 showed this awareness in only about 20% of trials, supporting limited, conditional introspective ability.

## Practical use

Provides an interventional experimental method for testing model self-explanations, useful for research on transparency, behavior debugging, and the trustworthiness of self-reports.

## Evidence and limitations

The experiments rely on artificial injections and specific prompts, so they do not demonstrate reliable introspection in natural settings, let alone consciousness. The meaning of the concept vectors and the underlying mechanisms remain uncertain.

[Source](https://www.anthropic.com/research/introspection)
