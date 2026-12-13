# Using Claude Code: Spending Your Effort

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-25

Based on the author's own tests with Opus 5.5 and Fable 5.1 plus analysis of Terminal-Bench 3.0, this guide explains what effort levels actually do: higher effort makes the model do more verification, edge-case testing, and autonomous judgment, at the cost of more tokens and time. The author gives rules of thumb—low effort for brainstorming and quick sketches, medium for routine feature work, high for tasks needing verification or with edge cases (like bug fixes in legacy code), and max for fully autonomous hard problems (like security vulnerability hunting). A suggested workflow: have the model interview you for requirements, implement at low effort, then verify at high effort.

## Practical use

Helps Claude Code users pick effort levels by task type and balance token cost against output quality; the Terminal-Bench 3.0 failure-type analysis and concrete task examples (e.g., html-js-filter improving from 1/5 to 5/5) help judge which tasks merit higher effort.

## Evidence and limitations

Data comes from the author's own internal runs with 5 attempts per task; Fable 5.1 had production safety interventions disabled and no network access for security tasks, and the numbers differ from public leaderboards and release posts. Some examples are toy tasks, and the conclusions are personal experience plus benchmark observations, not controlled research.

[Source](https://claude.dev/blog/spending-your-effort)
