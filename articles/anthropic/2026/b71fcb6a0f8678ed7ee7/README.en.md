# How Anthropic runs large-scale code migrations with Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-16

Using Bun's migration from Zig to Rust and an internal tool's migration from Python to TypeScript as examples, the article presents a six-step migration process with Claude Code: rules and dependency graph, stress testing, translation, compilation, running, and behavioral comparison. The core method is a rule-correction and verification loop, combined with parallel agents, adversarial review, and a mechanical task queue. Officially, the Bun migration produced a million lines of code in under two weeks, passed all existing tests before merge, but 19 regressions appeared after merge and were fixed.

## Practical use

Useful for planning a verification framework for language migrations, especially cross-language behavioral comparison, verifier fault testing, rules for tracing repeated errors, and centralized builds to control cost.

## Evidence and limitations

It is an internal engineering case and does not guarantee the same speed or quality for other codebases; Bun's API-priced consumption was about $165,000, and about 4% of the Rust code remains in unsafe blocks. The companion toolkit is a generic template, not the full process actually used in the case.

[Source](https://claude.com/resources/articles/ai-code-migration)
