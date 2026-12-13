# Building agents that reach production systems with MCP

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-22

The article compares three ways to connect agents to external systems—direct API calls, CLI, and MCP—and explains why production cloud agents tend to adopt MCP as a common protocol layer. It presents Anthropic's MCP server design patterns (remote servers, grouping tools by intent rather than endpoint, code-based orchestration for large interfaces, MCP Apps interactive UIs, elicitation, CIMD-based standardized authentication, and Vaults credential management) plus client-side context optimizations such as tool search and programmatic tool calling, and describes bundling MCP servers with skills as plugins.

## Practical use

Offers developers integrating their own systems with AI agents a basis for choosing an integration approach and concrete server- and client-side design patterns, usable as a checklist for production-grade MCP integrations.

## Evidence and limitations

The content is Anthropic's own experience summary based on its ecosystem (Claude products, the Claude directory, SDK data), and download and token-saving figures are company-reported. MCP Apps, URL-mode elicitation, and skills delivery extensions are features still in progress, and client support scope reflects what was stated at the time of writing.

[Source](https://claude.com/resources/articles/building-agents-that-reach-production-systems-with-mcp)
