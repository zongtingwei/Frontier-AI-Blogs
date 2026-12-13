# Extending Claude's capabilities with skills and MCP servers

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-19

This official post explains how Claude Skills and the Model Context Protocol (MCP) divide responsibilities: MCP provides secure, standardized connections to external tools and data, while Skills supply procedural knowledge teaching Claude how to use those connections within team workflows. It illustrates the combination with Notion meeting preparation and financial comparable-company analysis examples, noting that one Skill can orchestrate multiple MCP servers. It also warns about instruction conflicts between the two (e.g., JSON vs. markdown format mismatches), advising that MCP handle connectivity while Skills manage process and presentation.

## Practical use

Helps developers decide when to use Skills (multi-step workflows, consistency needs, capturing team knowledge) versus MCP (real-time data access, external system operations, file and API integration), with a comparison table and two example workflows to reference when designing agent architectures.

## Evidence and limitations

The content is official product documentation, and the examples reflect usage as described at the time of the blog; actual functionality and available skills may change with version updates. No independent evaluation data is provided.

[Source](https://claude.com/resources/articles/extending-claude-capabilities-with-skills-mcp-servers)
