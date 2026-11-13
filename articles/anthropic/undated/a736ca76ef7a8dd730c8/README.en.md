# Circuits Updates - September 2025

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Re-examining cross-language feature representations, the article finds that the intersection-over-union (IoU) of active features rises with sample length. Comparing first and last sentences of corresponding English-French passages, last sentences show higher cross-language feature overlap; the same comparison on unrelated passages shows the opposite direction. These preliminary experiments support the interpretation that models form richer representations over longer context, rather than overlap increases being caused by spurious activations or semantically unrelated features.

## Practical use

Offers a reusable controlled design for cross-language representation research: compare first and last sentences of both corresponding and unrelated texts to judge how context length affects feature similarity metrics.

## Evidence and limitations

The authors explicitly frame this as preliminary experiments; the results support one interpretation but do not fully rule out other mechanisms. The first/last sentence experiments mainly involve English and French and cannot be directly generalized to all languages and models.

[Source](https://transformer-circuits.pub/2025/september-update/index.html)
