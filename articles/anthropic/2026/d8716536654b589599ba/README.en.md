# Code Mode trims tool output in Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-12

Claude Code gained Code Mode, an experimental opt-in in which Claude wrote JavaScript to make several tool calls in one step, rather than directly requesting calls such as Bash, Read, or Edit and reading each result before proceeding. The code could call MCP tools, feed one result into the next call, and return only what Claude needed, such as a Slack thread's message count instead of the whole thread; tool calls remained visible and Ctrl+O displayed the code. Off by default and subject to change or removal in any release, it worked in interactive terminal sessions with a Claude subscription or Claude Console account on Claude Opus 5.5, Sonnet 5.5, Haiku 5.5, or Fable 5.2; trying it required setting CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 and running claude on version 2.1.323 or later.

## Practical use

Combines multiple tool calls and filters verbose output while preserving visibility into calls and generated code for inspection.

## Evidence and limitations

It was unavailable through cloud providers or gateways and for organizations using HIPAA configuration or zero data retention. Additional requirements were listed in the documentation, and the experimental feature could change or disappear in any release.

[Source](https://claude.com/changelog/claude-code-code-mode)
