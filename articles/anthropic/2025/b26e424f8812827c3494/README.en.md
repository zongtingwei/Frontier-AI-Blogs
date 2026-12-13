# Claude Code Power User Customization: How to Configure Hooks

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-11

This article explains how to configure Claude Code hooks, which are custom shell commands that execute automatically on specific events, allowing interception before/after actions, context injection, or auto-approval. It walks through eight hook events (PreToolUse, PermissionRequest, PostToolUse, PreCompact, SessionStart, Stop, SubagentStop, UserPromptSubmit), their trigger timing and common uses, with JSON configuration examples, matcher syntax, stdin input, exit-code/structured JSON output mechanisms, three levels of settings file locations, a 60-second default timeout, and security considerations.

## Practical use

Serves as an operational reference for configuring Claude Code hooks: choosing hook types per scenario (e.g., PostToolUse to run Prettier automatically, PermissionRequest to auto-approve test commands, SessionStart to inject git status) and debugging hooks using transcript files and logging wrapper scripts.

## Evidence and limitations

The content targets developers already familiar with Claude Code basics and is product-documentation style, with no hands-on benchmark data. Hooks run arbitrary shell commands with user privileges, so users must handle input validation and security risks themselves.

[Source](https://claude.com/resources/articles/how-to-configure-hooks)
