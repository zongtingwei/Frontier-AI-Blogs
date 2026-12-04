# Change Tool Definitions Mid-Conversation Without Losing Cache

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-22

Users could add a tool, change its schema, or move a server tool to a newer version partway through a conversation without invalidating the prompt cache. A `tool_addition` block in a mid-conversation system message could carry the full definition, allowing a long-running agent to retain savings from everything already cached.

## Practical use

This supports agents that need to change tool capabilities during an ongoing session without losing existing prompt-cache savings.

## Evidence and limitations

The feature was in beta on the Claude API with the `inline-tools-2026-09-15` header. With the MCP connector's `mcp-client-2026-09-15` header as well, the definition could be an MCP toolset.

[Source](https://claude.com/changelog/tools-in-mid-conversation-system-messages)
