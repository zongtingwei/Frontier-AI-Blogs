# Extending Claude's capabilities with skills and MCP servers

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-19

The article explains the division of responsibilities between Skills and MCP: MCP provides external tool and data connections, while Skills encode a team's methods, execution order, and delivery standards. Using comparable-company valuation and Notion meeting preparation as examples, it shows how to combine data retrieval, multi-step processing, formatting, and saving results. It recommends keeping generic tool-usage instructions in servers, assigning cross-tool workflows and presentation rules to Skills, and avoiding conflicting instructions between the two; it also notes Agent Skills had been released as an open standard at the time.

## Practical use

Helps teams judge whether a need is tool connectivity or process knowledge, and split reusable servers and skills accordingly, reducing the cost of repeatedly explaining work conventions.

## Evidence and limitations

It is a conceptual explanation with workflow examples, with no quantitative validation of reliability, efficiency, or compliance effects. Consistent execution is a design goal and cannot be assumed merely from configuring Skills and MCP.

[Source](https://claude.com/resources/articles/extending-claude-capabilities-with-skills-mcp-servers)
