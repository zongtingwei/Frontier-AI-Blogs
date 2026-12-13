# Built-in memory for Claude Managed Agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-23

The blog announces the public beta of built-in memory for Claude Managed Agents, enabling agents to learn across sessions. Memory is stored as files mounted on the filesystem, reusing bash and code execution capabilities, and includes scoped sharing of memory libraries, audit logs, version rollback, content erasure, and API export for independent management. It describes usage by four teams—Netflix, Rakuten, Wisedocs, and Ando—including Rakuten's reported 97% reduction in first-pass errors and Wisedocs' reported 30% faster document verification.

## Practical use

Readers can learn the memory feature's architecture (filesystem mounting), enterprise controls (permissions, audit logs, rollback, API export), and company-reported use cases and metrics, helping decide whether to adopt this memory layer instead of building custom retrieval infrastructure for multi-session agent workflows.

## Evidence and limitations

The feature was in public beta, so capabilities and interfaces may change; the 97% error reduction, 27% cost reduction, 34% latency reduction, and 30% speedup are company-reported figures without independent verification, and memory tuning was optimized for internal benchmarks with unknown general effectiveness.

[Source](https://claude.com/resources/articles/claude-managed-agents-memory)
