# MCP servers can now ship skills, run tasks, and more with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-24

Anthropic announced that Skills over MCP is generally available in Claude and Claude Code: MCP servers can ship skills alongside tools, and Claude loads them only when needed to reduce context usage, with skills updating with the server and requiring no extra installation. Tasks and Elicitation are also generally available: Tasks let servers run long operations in the background while Claude continues working and retrieves results later, and Elicitation lets servers pause mid-execution to request user input via forms or links, as Supabase does to confirm costs before creating paid projects or running destructive SQL. A File Uploads extension is upcoming, allowing PDFs, spreadsheets, and images to be passed directly to servers without going through the context window.

## Practical use

Developers can follow the documentation to add Skills, Tasks, Elicitation, and File Uploads support to MCP servers; these features are part of the open MCP specification and extensions and work in any compatible client. Users can also see how connectors like Shopify, HubSpot, and Atlassian use these capabilities for multi-step workflows.

## Evidence and limitations

The reported effects and use cases are blog descriptions and vendor claims (e.g., tool search cutting over 85% of tool-definition context usage in multi-server setups), and File Uploads was not fully released at publication. Feature rollout differs by plan: Skills over MCP is on by default for Pro, Max, and Ultra but off by default for Team and Enterprise, requiring organizations to enable it.

[Source](https://claude.com/resources/articles/skills-over-mcp-tasks-and-more)
