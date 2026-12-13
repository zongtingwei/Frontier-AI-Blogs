# How and when to use subagents in Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-07

The article explains Claude Code's subagent mechanism: each subagent is an isolated Claude instance with its own context window that returns only results and can run in parallel with configurable permissions. It lists scenarios suited to delegation (research tasks, multiple independent tasks, unbiased review, pre-commit verification, staged pipelines) and four invocation methods: conversational prompts, custom subagents (.claude/agents/), CLAUDE.md rules, and Skills/Hooks automation. It also covers cases where subagents are unsuitable, such as sequential dependent tasks, edits to the same file, and small tasks.

## Practical use

Helps developers decide when to delegate, write effective prompts (clear scope, explicit parallelism, specified output format), and codify repeated workflows via custom subagents and CLAUDE.md; its rules of thumb (e.g., delegate when reading 10+ files or handling 3+ independent tasks) apply directly to daily coding workflows.

## Evidence and limitations

Content reflects Claude Code features as of publication; specific commands (/agents, /tasks, Ctrl+B) and config paths may change across versions. Efficiency claims are official experiential advice without quantitative benchmarks, so current behavior should be checked against official docs.

[Source](https://claude.com/resources/articles/subagents-in-claude-code)
