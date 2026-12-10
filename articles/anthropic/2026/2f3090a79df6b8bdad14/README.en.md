# Claude Messages API supports asynchronous tools

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-09

Claude could then continue working while waiting for tools. An application could mark a custom tool result as `"status": "running"` and send the final result in a later message; adding `wait_20261101` to `tools` also let Claude wait when it had nothing else to do. Async tools were generally available on the Messages API and in public beta on Claude Managed Agents with Claude Opus 4.8 and newer models, but were unavailable in batch requests and for some organizations and platforms.

## Practical use

Developers can decouple long-running tool calls from their final results, avoid stopping agent work at every call, and design explicit waiting and resumption flows.

## Evidence and limitations

Applications must implement the running state and later final-result submission. General availability and public-beta scope differ, with model, batch-request, organization, and platform restrictions.

[Source](https://claude.com/changelog/async-tools-keep-claude-working)
