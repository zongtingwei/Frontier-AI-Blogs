# Redesigning source control at Anthropic

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-13

The article describes how Anthropic, responding to code growth from agentic programming, spent five months migrating its monorepo from Git to its own Scion system and built accompanying review tooling. Scion assumes clients are always online and reduces local data burden through server-side computation, incremental changesets, on-demand checkouts, and layered caching. Anthropic reports CPU and memory needs fell to about 1/200 of its previous Git mirror infrastructure, and code checkouts went from minutes to seconds, while engineers remain responsible for architectural tradeoffs and reviewing change intent.

## Practical use

Serves as a design reference for very large monorepos using server-side APIs, immutable object caching, sparse working copies, and incrementally derived indexes, and shows how agentic programming affects CI and review processes.

## Evidence and limitations

Performance and developer-efficiency figures are Anthropic internal reports from a special workload and model-usage budget. Scion depends on custom review, search, and CI and is not a general Git replacement.

[Source](https://www.anthropic.com/research/redesigning-source-control)
