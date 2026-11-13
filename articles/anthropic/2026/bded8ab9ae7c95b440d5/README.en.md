# Customize Claude Code with mods

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-01

The article introduces mods, then newly available in Claude Code: TypeScript functions shipped with plugins that can modify prompts, tool calls, permission requests, and the interface, in both the CLI and desktop app. Mods can run before or after events, replace or wrap them, compose by load order, and replace modularized built-in features. Teams can use them to add confirmations for production operations, auditing, and pipeline status displays, while managed environments limit some high-risk overrides through priority-loaded security modules.

## Practical use

Helps developers work out how to implement customization needs beyond hooks, and gives enterprises a reference for designing plugin load order, auditing, and permission controls.

## Evidence and limitations

Mods do not run in a sandbox and hold the same machine access as Claude Code. The specific restrictions of sec-default cannot be equated with comprehensive isolation of arbitrary plugin code.

[Source](https://claude.com/resources/articles/claude-code-mods)
