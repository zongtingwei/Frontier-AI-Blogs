# The path to an AI-native SDLC: where and how to start

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-17

This blog is a follow-up to Anthropic's AI-native SDLC playbook, answering how enterprises should get started. Prerequisites include: teams using Claude Code weekly on real work, agents able to read the codebase and ticketing system, session telemetry exported to existing monitoring, sandboxing agents first (Anthropic's internal sandbox reduced permission prompts by 84%), one-command test and build runs, and a designated DRI plus executive sponsor. It then lays out three steps: align on one speed metric and one quality metric while classifying work into exploratory/routine/critical risk tiers, measure wait times across lifecycle stages from planning to maintenance to find the biggest bottleneck, and fix that bottleneck with one team progressing from manual prompting to shadow mode to automation, comparing against baseline before scaling to more teams.

## Practical use

Gives engineering, security, and release leads a directly actionable starting checklist: six prerequisite checks, per-stage time measurement tables, crawl/walk/run maturity comparisons with fixes for common issues, a four-quadrant method for judging 30-day pilot results, and guidance on legacy codebases, large monorepos, and cross-team changes.

## Evidence and limitations

The content is based on Anthropic's internal practice and work with some customers, an official methodology piece rather than independent research; efficiency figures (e.g., 40% lower revert rate, 84% fewer permission prompts with sandboxing) are Anthropic- or customer-reported. PR Steward, Claude Approvals, and Claude Security were in beta at the time, and Claude Ship did not support zero-data-retention, HIPAA configurations, or customer-managed keys; availability should be confirmed against official documentation.

[Source](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start)
