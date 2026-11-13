# How Anthropic enables self-service data analytics with Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-03

The article attributes the main errors in self-service analytics to ambiguity between business concepts and data entities, stale documentation, and retrieval failures, and describes an internal setup combining authoritative datasets, a semantic layer, paired knowledge and process skills, and continuous validation. Anthropic reports 95% of business analytics queries are automated with roughly 95% overall accuracy, and internal evals show accuracy rising from no more than 21% to over 95% after adding skills. It emphasizes keeping data models and skill documentation in sync, checking effectiveness via ablations, source attribution, and user corrections.

## Practical use

Gives data teams a concrete build order: first govern metrics and data sources, then set up a small set of evals and knowledge routing, then add review, monitoring, and automated maintenance where it pays off.

## Evidence and limitations

The figures come from Anthropic's internal business and evals and should not be read as expected accuracy for other organizations; the authors explicitly note offline evals do not equal live performance, and plausible-but-uncorrected errors remain an unsolved problem.

[Source](https://claude.com/resources/articles/how-anthropic-enables-self-service-data-analytics-with-claude)
