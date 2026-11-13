# Shell + Skills + Compaction: Tips for long-running agents that do real work

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-11

The article explains how to combine Skills, the shell, and server-side context compaction to let agents sustain data processing, file updates, and application development. Skills load reusable procedures on demand, the shell provides the execution environment, and compaction maintains continuity over long tasks; practical tips cover explicit skill trigger conditions, negative examples and templates, container reuse, and saving deliverables. Security design emphasizes organization- and request-level network allowlists plus credentials injected via domain_secrets, with a Glean-specific evaluation showing the effect of how skills are organized.

## Practical use

Serves as an engineering checklist for long-task agents, improving procedure reuse, context management, file deliverables, and controlled network access.

## Evidence and limitations

Glean's accuracy and latency improvements come from one specific workflow and cannot be generalized to all agents. Skills and context compaction also do not guarantee correctness or fully deterministic execution.

[Source](https://developers.openai.com/blog/skills-shell-tips)
