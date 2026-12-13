# What a Task Costs on Opus 5.5

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-25

The post breaks down what a single task costs with Opus 5.5 in Claude Code: the number of turns, cache reads, output tokens (including thinking), and model choice together determine the bill. Opus 5.5 cuts input and output prices by 20% and cache-read prices by 60% versus Opus 5, with an official estimate of roughly 40% overall savings for typical workloads. It gives example pricing (input $4/M, output $20/M, cache reads $0.20/M) and cost-reduction practices: default to medium effort, give the model ways to verify its work, use Sonnet/Haiku subagents for retrieval, keep caches warm in long sessions, and use /compact and /clear at appropriate points.

## Practical use

Useful for estimating and optimizing Claude Code session costs: it explains how cache hit rate, effort level, and context size affect spend, shows how to check actual usage with /usage, and offers effort-level and model-pairing strategies to adjust settings.

## Evidence and limitations

Token counts and costs in the post are example estimates based on API list pricing, not guaranteed measurements; the 40% savings is an official estimate for typical workloads. The 18% plus 9% cost reduction from prompt auditing comes from an internal benchmark of 44 tickets that the author notes is illustrative only; the figures of $13 average daily enterprise spend and 90% of users under $30 are from official documentation at the time, and actual costs vary by codebase and usage.

[Source](https://claude.dev/blog/what-a-task-costs-on-opus-5-5)
