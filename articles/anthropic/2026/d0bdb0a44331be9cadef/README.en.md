# Loop engineering: Getting started with loops

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-30

The Claude Code team defines loops as agents repeating cycles of work until a stop condition is met, classifying them by trigger into four types: turn-based (triggered by user prompts), goal-based (/goal, controlled by deterministic exit conditions such as Lighthouse scores), scheduled (/loop and /schedule, for recurring tasks), and proactive (event-driven, no human present, composable with auto mode and dynamic workflows). The article also covers quality management approaches such as encoding verification steps in skills and using a second agent for code review, plus tips for controlling token usage via /usage, limiting intervals, and scripting deterministic work.

## Practical use

Provides developers using Claude Code with a comparison of loop types and an on-ramp: designing verification-focused SKILL.md files, setting /goal stop conditions, planning scheduled tasks, and running small pilots to control costs before scaling up.

## Evidence and limitations

Content is based on the Claude Code team's tooling and feature descriptions at the time of writing; dynamic workflows and /schedule are marked as research previews, so actual availability should be checked against official documentation. As an engineering practice guide, it offers no independent evaluation data supporting its effectiveness.

[Source](https://claude.com/resources/articles/getting-started-with-loops)
