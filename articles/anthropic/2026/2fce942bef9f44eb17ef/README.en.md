# Building Always-on Agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-13

An architecture guide for always-on agents, which mostly sleep and run periodically in response to events. It describes a core loop and five primitives: an event inbox (with deduplication, a single worker, and batching practices), timers (follow-ups and schedules), memory (directory-based storage of four file types: user instructions, notes, message history, and task progress), permissions (agent-injected credentials, an auto-mode classifier, and deferrable tool calls), and an outbox. It recommends concrete implementations, such as a database table for the inbox and storing in memory only information that cannot be looked up again.

## Practical use

Offers teams converting existing agents into proactive, cross-session, continuously running systems a concrete architectural blueprint with implementation details, including minimal implementations (database tables plus a background service) and how to avoid common failure modes.

## Evidence and limitations

It is an official engineering guide illustrated with the Claude ecosystem (Claude Code, Messages API, etc.) as of writing. Its cost data comes from specific benchmark reports (e.g., Opus 5.5 reducing per-task cost by 78% vs. Opus 5 on a long-horizon coding benchmark) and does not generalize; the architecture advice should be validated against your own systems.

[Source](https://claude.com/resources/articles/building-always-on-agents)
