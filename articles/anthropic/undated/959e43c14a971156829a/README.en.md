# Spotify cuts migration time by 90% with Claude Agent SDK

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

In July 2025, Spotify integrated the Claude Agent SDK into its Fleet Management framework as a background coding agent that generates merged pull requests from natural-language instructions, with formatting, lint, build, and test validation before submission. The company reports over 650 agent-generated PRs merged into production monthly, up to 90% engineering time saved on complex code migrations, and hundreds of engineers triggering automated code changes via Slack.

## Practical use

Shows a concrete architecture for large-scale semantic code migration using a background coding agent instead of AST/regex scripts (versioned prompts, Git orchestration, Slack triggers, hooks customization), plus company-reported efficiency figures and a validation workflow design worth referencing.

## Evidence and limitations

The figures are self-reported case results from Spotify and Anthropic, not independent benchmarks; the setup applies to Spotify's Backstage- and Fleet Management-based infrastructure, and migration outcomes vary by codebase and task type.

[Source](https://claude.com/customers/spotify)
