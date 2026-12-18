# MCP Tasks is now available in beta on Claude Managed Agents

Source: https://claude.com/changelog/mcp-tasks-on-claude-managed-agents

In Claude Managed Agents, an MCP server can now run a call as an [MCP Task](https://platform.claude.com/docs/en/managed-agents/async-tools-features#mcp-tasks), a background job that runs for up to 24 hours while your agent keeps working and replying to your messages.

To start, turn on [async tools](https://platform.claude.com/docs/en/managed-agents/async-tools-run) when you create a session by setting `async_tools` to `{"type": "enabled"}`. When an MCP Task finishes, its result goes back to your agent.

MCP Tasks is in beta on the Claude API, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) for [eligible models](https://platform.claude.com/docs/en/managed-agents/async-tools#feature-availability), and it works with MCP servers that support the MCP Tasks extension and protocol version `2026-07-28`.

You're billed for session runtime for as long as an MCP Task runs.
