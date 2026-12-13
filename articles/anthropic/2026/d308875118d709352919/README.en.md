# Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-18

The blog describes seven ways to customize Claude Code behavior: CLAUDE.md files, rules, skills, subagents, hooks, output styles, and appended system prompts. A table compares each method by load timing, compaction behavior, context cost, and appropriate use cases, along with common misuse examples—rules that must reliably execute belong in hooks rather than CLAUDE.md, long workflows belong in skills, and path-specific rules should carry a paths scope.

## Practical use

Helps developers choose the right carrier for each instruction based on load timing, context cost, and enforcement authority—for example, keeping a root CLAUDE.md under 200 lines, using hooks for deterministic automation, skills for procedural content, and subagents for isolated side tasks.

## Evidence and limitations

The content is an official Anthropic usage guide, i.e., product guidance rather than an experimental evaluation; specific behavior may change with Claude Code version updates.

[Source](https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more)
