# Claude Code Reduces Native Download Size and Memory Use

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-25

The announcement states that native install and auto-update downloads for Claude Code on Linux x64 fell from about 340 MB to about 75 MB because the native binary was compressed with zstd. Code loaded on demand rather than keeping the entire bundle in memory, saving roughly 40 to 70 MB per session according to the official report. Startup also became faster because sandbox and MCP setup no longer delayed the first frame.

## Practical use

It helps estimate download, update, and per-session memory costs on Linux x64 and identifies the startup changes involved.

## Evidence and limitations

The download figures apply only to Linux x64, memory savings are approximate official figures, and no test setup, other-platform results, or quantified startup improvement is supplied.

[Source](https://claude.com/changelog/claude-code-smaller-install)
