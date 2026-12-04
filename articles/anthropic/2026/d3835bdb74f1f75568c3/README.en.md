# Claude API Adds On-Demand Conversation Compaction

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-14

The post announced that applications could decide when to summarize a conversation instead of waiting for a limit. Sending the top-level `compaction` parameter returned a signed compaction block summarizing the submitted messages; later requests could send that block first in place of those messages. The request could run in the background, recent turns could remain verbatim after the summary, and the beta required the `compact-2026-09-04` header on select Claude API models.

## Practical use

It lets applications control long-conversation context on their own schedule while preserving recent turns word for word.

## Evidence and limitations

The beta covered only select models and required a dedicated header; the post provided no summary-quality, cost, or latency measurements.

[Source](https://claude.com/changelog/compaction-on-demand)
