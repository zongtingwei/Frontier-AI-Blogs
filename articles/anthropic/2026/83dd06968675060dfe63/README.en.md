# Organizations can standardize MCP servers for Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-02

Organizations could provide every Claude Code user with the same MCP servers from day one through the `managedMcpServers` managed setting. It supported HTTP or SSE servers using the same entry shape as `.mcp.json`, while entries specifying a command to run were skipped. `allowedMcpServers` governed only servers users added themselves; `deniedMcpServers` was required to keep a managed server off.

## Practical use

It standardizes team tool connections and clearly separates organization-managed, user-added, and explicitly denied server configurations.

## Evidence and limitations

Command-based entries are unsupported, and the announcement provides no complete configuration example, deployment procedure, or details of local user override behavior.

[Source](https://claude.com/changelog/claude-code-managed-mcp-servers)
