# Building agents that reach production systems with MCP

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-22

The article compares trade-offs among direct APIs, CLIs, and MCP, arguing remote MCP suits production agents that need cross-client use, authentication, and cloud execution. Engineering advice includes grouping tools by task intent, sandboxed code orchestration for large interfaces, loading tool definitions on demand, and handling tool results programmatically; it also discusses UI, standardized authorization, and skills, and reports context and token savings from internal testing.

## Practical use

Concrete reference for providers designing MCP interfaces and clients controlling context overhead, and for judging when keeping an API or CLI is still the better choice.

## Evidence and limitations

This is architecture advice based on vendor practice; the reported savings — over 85% fewer tokens for tool definitions and about 37% for complex workflows — come from specific tests and do not represent gains for all workloads, and some extensions were still in progress at the time.

[Source](https://claude.com/resources/articles/building-agents-that-reach-production-systems-with-mcp)
