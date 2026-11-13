# Agentic Coding Is Straining CI: How Anthropic Scaled Test Impact Analysis

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-14

Anthropic reports its CI job volume grew 25x in six months, causing persistent backlogs in its test selection service, which relied on historical test results stored in-process. Scaling up, sharding by package, and daily restarts only provided temporary relief. The team eventually moved state into an in-memory data store, made stateless listener workers append result logs, and had a separate consumer aggregate test history, enabling horizontal scaling; the authors say one engineer completed the refactor in three weeks and the service has since remained stable.

## Practical use

Offers a concrete design reference for fast-growing CI systems: separate event ingestion from history aggregation, move state out of the process, and monitor input/output counts and processing latency.

## Evidence and limitations

This is a single organization's engineering experience; the distributed approach carries higher operating costs, and the load growth and development pace may not generalize. Missing historical results made selection data stale, but this does not mean the affected code went unrun in CI.

[Source](https://claude.com/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic)
