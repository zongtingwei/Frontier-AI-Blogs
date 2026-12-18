# MCP Tasks enters beta on Claude Managed Agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-09

The blog announced that an MCP server could run a call as an MCP Task in the background for up to 24 hours, while the agent continued working and replying; the result returned to the agent when the task finished. Sessions had to enable async_tools at creation. The beta covered eligible models on the Claude API, Claude Platform on AWS, and Anthropic-managed Claude Models on Google Cloud.

## Practical use

Developers could move time-consuming tool calls into background jobs while keeping sessions responsive and receiving results upon completion.

## Evidence and limitations

The MCP server had to support the MCP Tasks extension and protocol version 2026-07-28; session runtime was billed for the entire task duration, and only eligible models were supported.

[Source](https://claude.com/changelog/mcp-tasks-on-claude-managed-agents)
