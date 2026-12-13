# Coding sessions are longer and use more context. Claude Opus 5.5 is built with that in mind.

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-24

The post describes cost optimizations in Claude Opus 5.5 for longer, more context-heavy coding sessions: a 20% price cut on input/output tokens and 60% on cache reads, with an official estimate that typical workloads cost about 40% less than Opus 5. It cites aggregated Claude Code data from March to September 2026 showing context per request grew 2.6x, the input-to-output token ratio rose from 189:1 to 324:1, and cache miss rates fell over 50%, noting that Claude Code protects caches by avoiding mid-session model switches and loading tools on demand.

## Practical use

Helps token-billed developers and teams understand Opus 5.5 pricing, check cache-read share with /usage, and lower long-session costs by picking a model at session start, compacting context before stepping away, and setting a one-hour cache lifetime.

## Evidence and limitations

Cost and usage figures are official self-reported estimates, and actual savings vary by task type: simple mechanical tasks see unchanged turn counts with savings coming mainly from the price cuts, while open-ended long tasks show larger gaps; the post advises users to measure themselves. The cached-token price comparison is based on competitor pricing as of the publication date.

[Source](https://claude.com/resources/articles/claude-opus-5-5-built-for-coding-sessions-that-use-more-context)
