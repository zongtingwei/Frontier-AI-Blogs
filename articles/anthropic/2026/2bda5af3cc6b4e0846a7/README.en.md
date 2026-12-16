# New memory disable control for Claude Desktop on third-party

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-10

The blog stated that admins can add mcp__memory to disabledBuiltinTools to turn off Claude's memory outside Code. If this entry was already being used to block an MCP server named memory, it now also turns off that memory functionality.

## Practical use

This can be used to disable memory outside Code in managed desktop environments and to review existing tool-disable configurations so the entry's additional effect is not overlooked.

## Evidence and limitations

The entry works only in Claude Desktop on third-party (3P) version 19.9903.0 and later; the blog does not describe behavior for other clients or versions.

[Source](https://claude.com/changelog/desktop-turn-off-memory)
