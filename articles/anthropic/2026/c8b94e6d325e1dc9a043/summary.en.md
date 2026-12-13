---
article_id: c8b94e6d325e1dc9a043
source_content_hash: 2ef8533a1a2bc849a3c15115988ec3c325cf6118233002524bd49bf0dac4bf03
source_summary_hash: 32ce15c8e0435c209eb96dd71fcf71e213ac9e1418bfda658f3fbe8a17ca59f4
generated_at: '2026-12-13T12:40:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: As of the publication date, a cached token on Opus 5.5 costs a fifth
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:53+00:00'
  input_hash: ef060d5eb194bbf4d6ca5410d7fd2ad4bd8caf6ad45d1e88793758ce286671e5
---

# Coding sessions are longer and use more context. Claude Opus 5.5 is built with that in mind.

The post describes cost optimizations in Claude Opus 5.5 for longer, more context-heavy coding sessions: a 20% price cut on input/output tokens and 60% on cache reads, with an official estimate that typical workloads cost about 40% less than Opus 5. It cites aggregated Claude Code data from March to September 2026 showing context per request grew 2.6x, the input-to-output token ratio rose from 189:1 to 324:1, and cache miss rates fell over 50%, noting that Claude Code protects caches by avoiding mid-session model switches and loading tools on demand.

## Practical use

Helps token-billed developers and teams understand Opus 5.5 pricing, check cache-read share with /usage, and lower long-session costs by picking a model at session start, compacting context before stepping away, and setting a one-hour cache lifetime.

## Evidence and limitations

Cost and usage figures are official self-reported estimates, and actual savings vary by task type: simple mechanical tasks see unchanged turn counts with savings coming mainly from the price cuts, while open-ended long tasks show larger gaps; the post advises users to measure themselves. The cached-token price comparison is based on competitor pricing as of the publication date.

[Source](https://claude.com/resources/articles/claude-opus-5-5-built-for-coding-sessions-that-use-more-context)
