# Enabling Claude Code to work more autonomously

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-29

The article covers upgrades to Claude Code at the time: a native VS Code extension beta, terminal interface 2.0, and checkpoints, with Sonnet 4.5 enabling longer and more complex development tasks. Checkpoints save code state before Claude makes changes, allowing restoration of code, conversation, or both; sub-agents, hooks, and background tasks support parallel work, automated checks, and long-running processes. It also introduces the Claude Agent SDK exposing core tools, context management, and permission frameworks.

## Practical use

A reference for developers choosing between IDE and terminal workflows and for arranging automated checks, background services, and restorable exploratory changes.

## Evidence and limitations

Checkpoints only cover Claude's edits, not user edits or bash commands, so the original recommends using them alongside version control. The article offers no quantified success rates for long tasks or restore completeness.

[Source](https://www.anthropic.com/news/enabling-claude-code-to-work-more-autonomously)
