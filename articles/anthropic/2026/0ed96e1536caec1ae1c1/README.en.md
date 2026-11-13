# Claude Code in the cloud: a field guide to cloud sessions

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-06

The article explains how Claude Code cloud sessions ran at the time: each task gets its own virtual machine and branch, execution continues after the local machine goes offline, and repos are accessed via restricted credentials. Using a small example repository, the author demonstrates parallel test fixes, documentation updates, and logging refactoring, showing how isolation reduces file and port conflicts and also its limitation that sessions cannot share fixes on other branches. The guide covers GitHub authorization, environment setup, bridging cloud and local work, and workflows requiring execution-verification commands.

## Practical use

Provides concrete guidance for splitting independent dev tasks, configuring cloud environments with runnable tests, and troubleshooting GitHub permissions, plus advice on splitting tasks by file boundaries and sequencing merges.

## Evidence and limitations

Timings and test results come from four real sessions on a small example repo with a fictional context and may not reflect large-project performance; with network set to None the Anthropic API is still reachable, and cloud isolation does not mean data never leaves the environment.

[Source](https://claude.dev/blog/claude-code-in-the-cloud)
