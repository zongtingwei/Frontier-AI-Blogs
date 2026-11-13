# Discovering types for entity disambiguation

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-02-07

The article uses roughly one hundred automatically discovered, non-mutually-exclusive types to disambiguate which entity a mention refers to: supervised data is constructed from Wikipedia links and Wikidata category relations, a neural network predicts types from context, and entities are ranked combined with link frequency. The team reported accuracies of 94.88% on CoNLL (YAGO) and 90.85% on TAC KBP 2010, exceeding the existing results listed in the paper.

## Practical use

Offers a concrete scheme for entity linking combining knowledge graphs, type prediction, and probabilistic inference; the type representation also supports adding new entities by specifying their category memberships.

## Evidence and limitations

Results are limited to the listed datasets; link frequency is noisy and requires heuristic correction, and the type system was discovered from a small Wikipedia subset. The accuracy upper bound under perfect type prediction is an idealized estimate, not an actual model result.

[Source](https://openai.com/index/discovering-types-for-entity-disambiguation)
