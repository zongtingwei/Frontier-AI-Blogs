# A harness for every task: dynamic workflows in Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-02

The blog introduces dynamic workflows in Claude Code: Claude can write and execute a JavaScript file on the fly, using special functions to spawn and coordinate subagents with independent context windows, with selectable models, optional separate worktrees, and resumability after interruption. The author argues the default single-context harness fails on long tasks through lazy completion, self-preference bias, and goal drift, and that workflows mitigate these via isolation and adversarial verification; common patterns covered include classification routing, fan-out synthesis, adversarial verification, tournaments, and iterative generation, with examples like debugging, ticket triage, resume ranking, and deep research. Anthropic notes token consumption is significantly higher, so workflows suit complex, high-value tasks.

## Practical use

Helps users judge when a dynamic workflow is worth creating for a Claude Code task, how to guide Claude with trigger words and detailed prompts, and how to store workflows in ~/.claude/workflows or share them via skills for reuse.

## Evidence and limitations

Dynamic workflows are a newly launched feature and best practices are still evolving; Anthropic acknowledges not every task needs one and token usage can rise substantially. Cases such as Bun's rewrite from Zig to Rust come from external developers, and the post offers no systematic evaluation data.

[Source](https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
