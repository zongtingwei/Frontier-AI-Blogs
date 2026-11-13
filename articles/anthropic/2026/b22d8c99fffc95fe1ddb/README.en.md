# Make long-running agents faster with message threads

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-02

The article introduces message threads in the Messages API, then entering public beta: the first request submits the full conversation, and subsequent requests send only new messages plus the previous response ID, reducing wait times from repeatedly re-uploading long sessions. The vendor reports that after enabling it by default for most Claude Code users, median time-to-first-token for requests of 500k to 1M tokens dropped by roughly 35%. Threads are stored encrypted in memory, never written to disk, and expire five minutes after the last request; the model still reads the full conversation each turn, so token usage is unchanged.

## Practical use

Useful for evaluating transfer optimization in long coding sessions, sequential screenshots, and document-heavy tasks; clients must keep the full history locally to re-establish a thread after it expires.

## Evidence and limitations

The 35% figure is vendor-reported latency data at specific context sizes, not an overall speedup for all tasks; the mechanism does not reduce token usage, and the feature was in public beta at the time.

[Source](https://claude.com/resources/articles/message-threads)
