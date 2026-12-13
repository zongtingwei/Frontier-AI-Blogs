# How Kepler built verifiable AI for financial services with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-30

After interviewing 147 financial institutions, Kepler built deterministic infrastructure as a trust and verification layer for AI, with Claude handling explanation and reasoning. In internal evaluations the team says Claude held constraints better over long multi-step tasks and proactively asked analysts to clarify ambiguity; the system uses Opus 4.7 for complex reasoning like intent decomposition and Sonnet 4.6 for high-throughput constrained tasks, plus a self-trained model mapping financial statement labels to standard classification codes with a company-reported 94% accuracy versus 38–46% for other models. The platform indexes 26M+ SEC filings, 50M+ public documents, and 1M+ private documents across 14,000+ companies and 27 markets, letting analysts trace every number back to the source line item.

## Practical use

Demonstrates a 'model reasoning + deterministic computation' separation architecture, including matching models to stages, building automated evaluation pipelines, and provenance/audit logging from day one (SOC 2 Type II certified, ISO 27001 in progress) — a useful reference for deploying AI in highly regulated sectors like finance.

## Evidence and limitations

This is a vendor case study with self-reported data; indexing volume, model comparisons, and the 94% accuracy figure are Kepler's own claims with no third-party audit. Product details reflect the state at publication and real-world performance needs independent verification.

[Source](https://claude.com/resources/articles/how-kepler-built-verifiable-ai-for-financial-services-with-claude)
