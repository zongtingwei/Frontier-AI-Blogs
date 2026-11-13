# Abstractive Red-Teaming of Language Model Character

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The research proposes abstractive red-teaming: searching for natural-language descriptions of user-query categories, then generating concrete questions, evaluating responses, and aggregating violation severity to surface rare character failures triggered by seemingly ordinary queries. The authors propose two search algorithms—category-level reinforcement learning and query-category iteration—that outperform random category sampling across seven models and twelve character principles, finding that combinations of language, format, and topic can elicit discriminatory content or inappropriate advice.

## Practical use

Provides interpretable failure categories for pre-deployment audits, usable as supplementary test sets, targeted training data, and design references for risk-interaction classifiers.

## Evidence and limitations

Conclusions are limited to the tested models, principles, and generation/scoring components trained on public query data; real-world violation rates in deployment were not directly measured. The link to spurious correlations in post-training data is only an author hypothesis.

[Source](https://alignment.anthropic.com/2026/abstractive-red-teaming)
