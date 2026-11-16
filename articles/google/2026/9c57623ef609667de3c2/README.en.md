# Gemini API Managed Agents Adds Gemini 3.6 Flash Default, Environment Hooks, and Budget Controls

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-28

The blog describes updates to Gemini API Managed Agents: the antigravity-preview-05-2026 agent now runs Gemini 3.6 Flash by default, with explicit model selection such as Gemini 3.5 Flash-Lite via agent_config.model; environment hooks run custom scripts before or after each tool call via a .agents/hooks.json file, supporting regex matching, call denial, and HTTP handlers; additional features include free tier access, max_total_tokens budget control (execution pauses with status incomplete and can be continued), cron-based scheduled triggers, and an Environments API to list and delete sandbox sessions.

## Practical use

Developers can add security gates and auto-formatting scripts to agent tool calls, cap token consumption in multi-turn autonomous tasks, automate recurring jobs with triggers, and proactively clean up sandboxes.

## Evidence and limitations

Model and pricing information reflects official reporting at publication time; the customer case (OffDeal) is a self-reported usage and unverified independently.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/expanding-managed-agents-gemini-api-3-6-flash-hooks)
