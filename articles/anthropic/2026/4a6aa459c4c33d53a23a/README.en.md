# Getting started with Claude Code mods

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-01

Using Token Weather, a mod that displays context usage, as an example, the article explains the then-current Claude Code mod plugin structure: event hooks, UI drawing, hot reloading, state persistence, and testing/release workflows. A mod is a persistent in-session JavaScript or TypeScript module that can observe, rewrite, or directly respond to events through hook chains, using host state to retain data across reloads. The tutorial also shows Blast Radius for reviewing dangerous commands and Replay Theater for stepping through file modifications.

## Practical use

Provides reusable plugin development steps, useful for building context dashboards, team workflow prompts, and modification-review interfaces, with particular detail on state persistence and event-chain collaboration.

## Evidence and limitations

The tutorial targets Claude Code 2.1.287 and later as of writing, APIs may change, and some characters in the provided text are garbled; the command-review example can be bypassed via aliases or scripts and cannot replace permission rules, and third-party mods carry Claude Code's access capabilities.

[Source](https://claude.dev/blog/getting-started-with-claude-code-mods)
