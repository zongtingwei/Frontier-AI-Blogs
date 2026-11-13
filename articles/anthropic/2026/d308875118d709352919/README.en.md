# Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-18

The article compares seven behavior-customization mechanisms in Claude Code, explaining when each applies based on load timing, context cost, retention after compaction, and instruction weight. It recommends using CLAUDE.md for project common knowledge, path-scoped rules for local constraints, skills for reusable workflows, subagents for isolating side tasks, and hooks for automation, while distinguishing output styles from appended system prompts. For behavior that must be strictly blocked, it emphasizes enforcing constraints via hooks, permissions, and managed settings.

## Practical use

Serves as a decision reference for organizing team agent configurations, helping reduce irrelevant instructions occupying context long-term, and distinguishing textual instructions the model follows from enforced, execution-level controls.

## Evidence and limitations

It is a configuration guide of its time, not a comparative evaluation of how well each mechanism works. Although hooks trigger by event, prompt- and agent-type outputs still depend on model judgment, so not all hooks should be treated as deterministic enforcement.

[Source](https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more)
