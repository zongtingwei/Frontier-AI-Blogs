# Thinking summaries no longer stream on Claude Opus 5.6 and Claude Sonnet 5.6

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

A changelog entry notes that on Claude Opus 5.6 and Claude Sonnet 5.6, thinking summaries are no longer streamed; each summary is returned in one piece when its thinking block finishes, while response text still streams normally. Apps relying on streamed thinking summaries to show progress can switch to streaming token counts (beta). Earlier models are unaffected.

## Practical use

Alerts developers whose apps depend on streaming thinking summaries about the behavior change and points them to streaming token counts (beta) or adjusted progress-display logic.

## Evidence and limitations

It is only a brief official changelog entry with no reason for the change or implementation details; the token count feature is marked beta.

[Source](https://claude.com/changelog/thinking-summaries-no-longer-stream)
