# Introducing routines in Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-14

The article introduces routines, launched at the time as a research preview: prompts, repositories, and connector configurations packaged as repeatable cloud automations triggered by schedules, API requests, or GitHub events, without keeping a local machine on. GitHub routines create sessions for PRs matching filters and keep receiving comments and CI updates; cited uses include triage, documentation sync, deployment checks, and custom code review, with runs consuming subscription quota and subject to daily limits.

## Practical use

Helps teams map recurring development work to scheduled, API, or repository-event-triggered flows, and to account for quota and session organization before designing automations.

## Evidence and limitations

The listed workflows are application patterns, not evidence of fix success rates or deployment safety; webhooks started with GitHub at the time, and while the text lists Ultra availability, it does not specify its daily run limit.

[Source](https://claude.com/resources/articles/introducing-routines-in-claude-code)
