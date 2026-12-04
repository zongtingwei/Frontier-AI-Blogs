# Change tools during a conversation while preserving the prompt cache

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-24

The changelog states that a conversation's tool list no longer has to remain fixed: tools can be added or removed between turns while the prompt cache stays intact. An agent can therefore pick up a tool when a task requires it and retain the cache savings; requests must include the mid-conversation-tool-changes-2026-07-01 header.

## Practical use

It helps developers adjust an agent's toolset to the task without losing the existing prompt cache when the tool list changes.

## Evidence and limitations

The capability was in beta on Claude Fable 5, Claude Mythos 5, Claude Opus 5, and Claude Opus 4.8. Support for other models is not stated, and actual cost savings are not quantified.

[Source](https://claude.com/changelog/mid-conversation-tool-changes-beta)
