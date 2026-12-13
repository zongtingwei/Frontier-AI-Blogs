# Getting started with Claude Code mods

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-01

This tutorial introduces Claude Code mods: JavaScript/TypeScript plugin modules that run inside a session, register hooks via register(on), and can observe, rewrite, or intercept events and draw custom UI. Starting from an empty folder, it builds an ~80-line Token Weather mod (showing a context-window usage forecast above the prompt) and demonstrates two examples: Blast Radius (a confirmation panel for risky Bash commands) and Replay Theater (replaying the round's file edits diff by diff), also covering validation, testing, and sharing via the marketplace. Mods are enabled by default and require Claude Code 2.1.287 or later.

## Practical use

Serves as a hands-on guide to writing your first Claude Code mod, covering the hook chain (observe/rewrite/answer actions), $.state persistence, hot-reload caveats, and tools like claude plugin validate/test; sample code can be compared against the anthropics/claude-code-playground repo.

## Evidence and limitations

It is an official tutorial based on a specific version's (2.1.287+) API, so interface details may change across versions. Blast Radius's author notes it is only a safety net, not a permission system—reading command text cannot intercept $() wrappers, aliases, or script invocations. At publication time, Anthropic's official Claude Code repo contained a mods/ directory with official mod source code and tests for reference.

[Source](https://claude.dev/blog/getting-started-with-claude-code-mods)
