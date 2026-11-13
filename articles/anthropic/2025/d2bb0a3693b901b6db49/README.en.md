# Remote MCP support in Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-18

Claude Code gained remote MCP support at the time, allowing it to read tools and resources exposed by third-party services and perform actions in them without maintaining local servers. Using Sentry error debugging and Linear project context as examples, it shows how developers can connect coding and project work in the terminal; remote services are maintained by vendors with native OAuth account connection.

## Practical use

Suited to teams wanting to bring issue trackers, knowledge bases, and development tools into coding workflows; the remote service integration and authentication approaches can reduce maintenance burden.

## Evidence and limitations

The article gives no compatibility list, reliability testing, or security audit results. Vendor-managed operations and OAuth do not mean all remote services have the same security and availability.

[Source](https://claude.com/resources/articles/claude-code-remote-mcp)
