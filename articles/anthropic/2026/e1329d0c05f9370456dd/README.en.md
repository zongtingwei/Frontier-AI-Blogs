# Agentic coding is straining CI. Here's how we scaled test impact analysis at Anthropic

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-14

Anthropic describes how its test impact analysis service (a listener recording results and a selector deciding which tests a PR runs) repeatedly buckled after CI jobs grew 25x in six months and repo tests grew 10x. Three quick fixes each failed—doubling machine cores lasted about 70 days, sharding by package 29 days, and daily restarts less than a day. Following Claude's suggestion, one engineer rebuilt it in three weeks as a stateless distributed architecture (listeners append to an in-memory journal, with separate consumer processes aggregating per-test history every few seconds), after which the service stayed stable.

## Practical use

Offers a reference for teams facing exponential CI load from agent-driven code generation: avoid single-instance critical services, move state out of process early, add observability (e.g., monitoring listener lag with Claude long-session alerting), and plan capacity for 25x load.

## Evidence and limitations

Data comes from Anthropic's internal engineering practice; team size, codebase traits, and load curves differ from other organizations. Efficiency claims (e.g., redesign cut from about a quarter to three weeks) are author-reported without independent verification, and the fix survival times (70, 29, under 1 day) reflect that specific load at the time.

[Source](https://claude.com/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic)
