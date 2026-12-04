# Forked Claude Code subagents inherit conversation context

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-13

The changelog states that forking is enabled by default in Claude Code. A subagent started with `subagent_type: "fork"` inherits the full conversation and prompt cache instead of starting with blank context; in interactive sessions, agent spawns that are not teammates also run in the background by default, allowing continued work.

## Practical use

Forking lets subagents use prior discussion and cached context, while background execution reduces interruption to the main workflow.

## Evidence and limitations

Full context inheritance applies to fork-type subagents, and default background execution is described only for non-teammate agents in interactive sessions.

[Source](https://claude.com/changelog/claude-code-subagent-forking)
