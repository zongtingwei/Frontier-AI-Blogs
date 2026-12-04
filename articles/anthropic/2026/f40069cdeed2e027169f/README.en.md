# Claude Managed Agents adds web domain controls

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-19

The changelog introduces `allowed_domains` and `blocked_domains` settings on `web_search` and `web_fetch` to control which websites an agent reads. Sessions in self-hosted sandboxes can also attach memory stores, which Python, TypeScript, and Go workers download and synchronize; the Console session viewer adds a timeline minimap, model-request-grouped transcripts, and an Inspector for costs, raw events, tool statistics, and thread activity.

## Practical use

These controls help restrict web access, maintain sandbox memory, and diagnose session time, spending, and tool use.

## Evidence and limitations

Domain controls apply to the specified web tools, while memory-store attachment is described for self-hosted sandbox sessions.

[Source](https://claude.com/changelog/managed-agents-web-domains)
