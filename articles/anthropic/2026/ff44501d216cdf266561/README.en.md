# Redesigning source control at Anthropic

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-13

Anthropic reports that Claude-driven automated coding raised daily merged code changes from about 2,500 to over 30,000, which git mirroring and snapshot solutions could not support. Over five months, a seven-person team migrated the monorepo (nearly 100 GB of main-branch history, tens of millions of checkouts per day) to Scion, a purpose-built centralized version control system, plus the Antique code review tool and related components. Scion is designed around always-on clients, server-side centralized commit and merge handling, and on-demand sparse/virtualized checkouts, achieving over 99% server cache hit rate, 200x smaller infrastructure CPU and memory footprint than the prior git mirror architecture, CI checkout speedups of two orders of magnitude, and 25% CPU capacity savings.

## Practical use

Provides a concrete case study and design principles (server-side query APIs, sparse and virtualized checkouts, lock-free incremental commits) for assessing how large-scale agent coding stresses version control and CI infrastructure, plus suggestions for improving git server-side architecture without abandoning the git model.

## Evidence and limitations

Anthropic states Scion is not suitable as a general git replacement, and its highly customized companion components cannot be offered externally. Efficiency and performance figures are company-reported and based on Anthropic's unique workload and Claude usage, so other organizations cannot easily replicate them.

[Source](https://www.anthropic.com/research/redesigning-source-control)
