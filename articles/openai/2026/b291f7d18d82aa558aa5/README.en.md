# How OpenAI Uses Codex

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-14

This post describes how OpenAI teams including Security, Product Engineering, Frontend, API, Infrastructure, and Performance Engineering use Codex daily for seven task types: understanding unfamiliar code and tracing data flow, multi-file refactoring and migrations, finding performance bottlenecks, filling in test coverage and edge cases, scaffolding boilerplate, preserving work context during fragmented schedules, and exploring alternatives or finding similar bugs. Recommended practices include generating an implementation plan in Ask Mode before switching to Code Mode, sizing tasks at roughly an hour or a few hundred lines of code, configuring startup scripts, environment variables, and network access, writing GitHub Issue-style prompts with file paths and diffs, treating the task queue as a lightweight to-do list, using AGENTS.md for persistent context such as naming conventions and business logic, and using Best-of-N to generate multiple options and pick the best.

## Practical use

Gives engineering teams using AI coding tools a concrete checklist of use cases and reusable example prompts for planning internal rollout, environment setup, and prompt organization.

## Evidence and limitations

Based on OpenAI engineer interviews and internal usage data—company self-reported with no third-party evaluation; Codex was noted as a research preview at the time, so task-sizing advice may change as models improve, and example prompts need adapting to specific codebases.

[Source](https://openai.com/business/learn/how-openai-uses-codex)
