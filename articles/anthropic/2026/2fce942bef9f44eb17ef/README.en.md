# Five core primitives for building always-on agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-13

The article describes an architecture in which always-on agents spend most of their time asleep, wake for event-triggered runs, execute tasks within sessions, and write state back to storage. It breaks down five core primitives—an event inbox, timers, memory, permissions, and an outbox—and implementation details such as database tables for event queues, a single worker to prevent concurrency conflicts, storing only information that cannot be queried again, proxy-based credential injection, and deferred tool calls for high-risk operations.

## Practical use

It provides an implementable architecture reference for persistent background agents that act proactively, such as scheduled reminders and monitoring products. Practical engineering guidance covers event deduplication, event batching, session compression, and message-frequency tuning.

## Evidence and limitations

This is an official engineering guide based on experience with Claude products, including Claude Code's auto mode and the memory tool. Specific cost figures—including a reported 78% lower cost per solved task for Opus 5.5 versus Opus 5 on one long-horizon coding benchmark—come from official benchmark reports, and actual results vary by workload.

[Source](https://claude.com/resources/articles/building-always-on-agents)
