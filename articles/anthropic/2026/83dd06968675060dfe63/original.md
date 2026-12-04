# Organizations can give every Claude Code user the same MCP servers

Source: https://claude.com/changelog/claude-code-managed-mcp-servers

Organizations can now give every Claude Code user the same MCP servers from day one. The `managedMcpServers` managed setting provides HTTP or SSE servers using the same entry shape as `.mcp.json`. Entries that name a command to run are skipped.

`allowedMcpServers` governs only the servers users add themselves. To keep a managed server off, use `deniedMcpServers`.
