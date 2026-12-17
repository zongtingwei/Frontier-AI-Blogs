# File Transfers with Managed MCP Servers

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-16

The blog announced that Claude Desktop could send session files to http servers in third-party managedMcpServers and save files returned by those servers, except in SSH and WSL sessions. Sending and saving were each off by default and were enabled respectively by mcpFileUploadsEnabled and mcpFileDownloadsEnabled, with each setting applying to all such servers at once; Desktop version 19.28495.1 or later was required.

## Practical use

Administrators can use these settings to configure file exchange between the desktop client and managed MCP servers while reviewing the full server trust scope before enablement.

## Evidence and limitations

Each switch covers every relevant server, so it is appropriate only when administrators trust all of them; SSH and WSL sessions and older versions are excluded.

[Source](https://claude.com/changelog/desktop-3p-mcp-file-transfers)
