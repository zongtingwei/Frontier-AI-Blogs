# Idle Conversation Summaries in VS Code and Desktop

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-30

The changelog said idle compaction also ran in the VS Code extension and in Claude Desktop's Code tab for sessions on the local machine or over SSH. A conversation of at least 200K tokens left idle for about an hour was summarized; if the prompt cache had expired, the next message sent the summary instead of the whole conversation. Users saw the notice "a summary written while you were away" and could disable the feature by setting idleCompaction to false in settings.json.

## Practical use

Users handling very long coding sessions could understand how context changed after cache expiration and use the documented setting to control automatic summarization.

## Evidence and limitations

The trigger required at least 200K tokens and about an hour of idleness, and sending the summary instead of the full conversation depended on prompt-cache expiration. The changelog specified only these VS Code and Desktop contexts, not every session.

[Source](https://claude.com/changelog/idle-compaction-vs-code-and-desktop)
