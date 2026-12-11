# Add Remote MCP Connectors from the Terminal

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-03

The post introduced adding a remote MCP server to a claude.ai account as a connector by running claude mcp add --web with a name and the server's https:// address. Claude Code usually opens claude.ai in a browser or prints a link for completion. The connector belongs to the account, leaves the Claude Code configuration unchanged, and works in both claude.ai and Claude Code.

## Practical use

This lets users initiate connector setup from the terminal and reuse account-level connectors without configuring both products separately.

## Evidence and limitations

The --web option was available to users signed in with claude.ai on Pro, Max, Ultra, Team, and Enterprise plans in eligible setups. On Team and Enterprise plans, users could connect servers their organization had added, while Owners could add others.

[Source](https://claude.com/changelog/add-connectors-from-your-terminal)
