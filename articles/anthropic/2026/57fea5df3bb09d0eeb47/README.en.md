# Screen Reader Mode for Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-14

The blog introduced an opt-in Claude Code mode that rendered the interface as plain text, allowing screen-reader users to follow what Claude was doing without the terminal layout getting in the way. It could be enabled with claude --ax-screen-reader, by setting CLAUDE_AX_SCREEN_READER=1, or by adding "axScreenReader": true to settings.

## Practical use

It gives screen-reader users three explicit configuration options for following Claude Code activity through a plain-text interface.

## Evidence and limitations

The mode was opt-in. The blog covered only Claude Code's interface rendering and did not provide compatibility testing or accessibility evaluations for particular screen readers.

[Source](https://claude.com/changelog/claude-code-screen-reader-mode)
