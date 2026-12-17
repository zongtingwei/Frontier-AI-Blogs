# Rethinking Claude Code best practices

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-16

The blog argues that Claude Code best practices have shifted from writing good prompts to configuring the environment. It covers four areas: cleaning stale emphasis instructions from CLAUDE.md and running /doctor prompt-audit; replacing per-action approval with an auto mode classifier plus deny rules; enforcing code quality with acceptance tests, a verify skill, Stop hooks, and CI; and orchestrating tasks via the Projects coordinator or multi-session setups. It also details specific configurations such as sandboxing command side effects, isolated cloud session environments, and CODEOWNERS protection for test files.

## Practical use

Readers can follow the steps directly to configure a repository—trim instruction files, set up autoMode and deny rules, write check.sh and on-stop.sh hooks, and configure CI and code review—so unsupervised long-running sessions run safely and produce code that passes checks; the post ends with a complete paste-ready configuration prompt.

## Evidence and limitations

Some features are conditional: cloud sessions require Pro/Max/Ultra/Team/Enterprise subscriptions, Projects is in beta, scheduled tasks are a research preview, native Windows lacks sandboxing, and Linux requires bubblewrap and socat. The blog acknowledges sandboxing is not a security boundary and auto mode reduces but does not eliminate risk; the auto mode versus manual approval comparison comes from an injected-dangerous-command experiment with 1,053 paid testers and may not reflect real-world occurrence in normal sessions.

[Source](https://claude.dev/blog/rethinking-claude-code-best-practices)
