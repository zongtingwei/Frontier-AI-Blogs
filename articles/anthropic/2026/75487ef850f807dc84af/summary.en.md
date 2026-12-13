---
article_id: 75487ef850f807dc84af
source_content_hash: c6feef743b6f326aafccf8d363125246bfcbf3b5e77ce40e90548b5a637bdbde
source_summary_hash: 00b1b618f255c0454b0878806e250cd47d8bebcd38d50a347b94e25316eeb68c
generated_at: '2026-12-13T12:41:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Memory is built for enterprise deployments, with scoped permissions,
  audit logs, and full programmatic control.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:52+00:00'
  input_hash: bc6d2b4e40257e810d205d333f2eb9b9d1c75c84f45278e759b93dac2033bc6f
---

# Built-in memory for Claude Managed Agents

The blog announces the public beta of built-in memory for Claude Managed Agents, enabling agents to learn across sessions. Memory is stored as files mounted on the filesystem, reusing bash and code execution capabilities, and includes scoped sharing of memory libraries, audit logs, version rollback, content erasure, and API export for independent management. It describes usage by four teams—Netflix, Rakuten, Wisedocs, and Ando—including Rakuten's reported 97% reduction in first-pass errors and Wisedocs' reported 30% faster document verification.

## Practical use

Readers can learn the memory feature's architecture (filesystem mounting), enterprise controls (permissions, audit logs, rollback, API export), and company-reported use cases and metrics, helping decide whether to adopt this memory layer instead of building custom retrieval infrastructure for multi-session agent workflows.

## Evidence and limitations

The feature was in public beta, so capabilities and interfaces may change; the 97% error reduction, 27% cost reduction, 34% latency reduction, and 30% speedup are company-reported figures without independent verification, and memory tuning was optimized for internal benchmarks with unknown general effectiveness.

[Source](https://claude.com/resources/articles/claude-managed-agents-memory)
