# Claude Code Fast Mode Supported on Google Cloud

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-10

The changelog says fast mode in Claude Code was available with Claude Fable 5.2 on Google Cloud in the Global, US, and EU regions, requiring Claude Code 2.1.322 or later. If Google Cloud refused a fast-mode request, Claude Code fell back to standard speed.

## Practical use

This gave teams running Claude Code on Google Cloud the supported regions, minimum version, and fallback behavior needed to configure faster output and anticipate refused requests.

## Evidence and limitations

The announcement applied only to the listed regions and versions. A request refused by Google Cloud did not remain in fast mode and instead continued at standard speed.

[Source](https://claude.com/changelog/claude-code-fast-mode-google-cloud)
