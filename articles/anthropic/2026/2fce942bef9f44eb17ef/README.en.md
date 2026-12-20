# Building always-on agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-13

An official resource article explains the runtime model for always-on agents: the agent works in a recurring cycle of "event arrives, run in session, write back state, sleep," rather than being truly always online. It details five core primitives and how to implement them: an event inbox (persistent event table plus worker), timers (follow-up and schedule types, triggered by scheduler polling), memory (storing only content that cannot be re-queried, such as user instructions, preferences, and progress), permissions (credential proxy, auto-mode classifier, deferrable tool calls), and an outbox (results delivered by a dispatcher). It also notes that per-run context loading should stay lean, with prompt caching used to reduce costs.

## Practical use

Useful for designing background agent architectures that maintain state across sessions and act proactively; the five primitives' data tables and component breakdown (inbox, timer tables, memory file directory, credential proxy, outbox) can be adopted directly, along with engineering practices like event deduplication, a single worker, batch-merging events, and tuning message frequency via evals.

## Evidence and limitations

This is architectural guidance, not directly deployable code. The article is implemented against the authors' own products such as Claude Code and the Messages API, and cost figures (e.g., Opus 5.5 solving tasks at 78% lower cost per task than Opus 5 on a long-horizon coding benchmark, and 40% lower on typical workloads) come from a single self-reported benchmark.

[Source](https://claude.com/resources/articles/building-always-on-agents)
