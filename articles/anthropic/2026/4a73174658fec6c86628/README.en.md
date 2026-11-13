# Introducing dynamic workflows in Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-28

The article describes Claude Code's dynamic workflows: an orchestration script breaks tasks into subtasks and dispatches tens to hundreds of parallel subagents, with independent review and counterargument checks to aggregate results, supporting long runs and resumption after interruptions. As an example, the vendor reports a Bun migration from Zig to Rust that took 11 days from first commit to merge, with a 99.8% pass rate on the existing test suite, though it was not yet in production at that time. Usage is notably higher than in ordinary sessions.

## Practical use

Useful for understanding orchestration patterns for large migrations, repo-wide bug hunts, and multi-round verification, and for choosing well-scoped pilot tasks and estimating resource costs.

## Evidence and limitations

The Bun data is a single case, and passing tests does not guarantee full behavioral equivalence or production reliability; the article offers no systematic controlled evaluation, and the plan/enablement details reflect only what was stated at the time.

[Source](https://claude.com/resources/articles/introducing-dynamic-workflows-in-claude-code)
