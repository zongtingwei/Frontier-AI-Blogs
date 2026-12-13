---
article_id: 92140fd9b4c9af6917f3
source_content_hash: 0d6d043d17d319d4c795db1e3a75f1f0f09c0826395f6639537c3f70855e002c
source_summary_hash: d83736e561ba39a86c7fc2157b1ce9eae6cee5a9cc7ff67c6313cca318c6a5bf
generated_at: '2026-12-13T12:41:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Teams tend to converge on three approaches for connecting them to external
  systems
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:48+00:00'
  input_hash: 8fcad1be59e31dfe8fd407bbea30ede973319e9c4b1082c53ee3a5fa59ae6e37
---

# Building agents that reach production systems with MCP

The article compares three ways to connect agents to external systems—direct API calls, CLI, and MCP—and explains why production cloud agents tend to adopt MCP as a common protocol layer. It presents Anthropic's MCP server design patterns (remote servers, grouping tools by intent rather than endpoint, code-based orchestration for large interfaces, MCP Apps interactive UIs, elicitation, CIMD-based standardized authentication, and Vaults credential management) plus client-side context optimizations such as tool search and programmatic tool calling, and describes bundling MCP servers with skills as plugins.

## Practical use

Offers developers integrating their own systems with AI agents a basis for choosing an integration approach and concrete server- and client-side design patterns, usable as a checklist for production-grade MCP integrations.

## Evidence and limitations

The content is Anthropic's own experience summary based on its ecosystem (Claude products, the Claude directory, SDK data), and download and token-saving figures are company-reported. MCP Apps, URL-mode elicitation, and skills delivery extensions are features still in progress, and client support scope reflects what was stated at the time of writing.

[Source](https://claude.com/resources/articles/building-agents-that-reach-production-systems-with-mcp)
