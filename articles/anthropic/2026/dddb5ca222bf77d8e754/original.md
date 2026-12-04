# Change a tool's definition mid-conversation and keep your cache

Source: https://claude.com/changelog/tools-in-mid-conversation-system-messages

You can now add a tool, change its schema, or move a server tool to a newer version partway through a conversation without invalidating the prompt cache.

A `tool_addition` block in a mid-conversation system message can carry the tool's full definition, so a long-running agent keeps the savings from everything already cached.

It's in beta on the Claude API with the `inline-tools-2026-09-15` header. With the MCP connector's `mcp-client-2026-09-15` header as well, the definition can be an MCP toolset.
