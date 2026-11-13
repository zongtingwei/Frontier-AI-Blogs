# How and when to use subagents in Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-07

The article explains how Claude Code subagents run code exploration, modification, or review in their own contexts and return only relevant results to the main session, suiting heavy material reading, independent tasks, and verification needing a fresh perspective. It maps the different roles of natural-language invocation, custom subagents, CLAUDE.md, skills, and hooks, recommending that teams first clarify task scope and deliverable format, then gradually automate repeated workflows while weighing startup overhead, dependencies, and parallel-edit conflicts.

## Practical use

Helps decide which code tasks are worth delegating, and design handoffs and permission configuration across research, implementation, and review in teams.

## Evidence and limitations

This is a usage guide without controlled efficiency measurements. Small tasks, tightly dependent workflows, and same-file edits may not benefit, and the subagents described cannot communicate with each other directly.

[Source](https://claude.com/resources/articles/subagents-in-claude-code)
