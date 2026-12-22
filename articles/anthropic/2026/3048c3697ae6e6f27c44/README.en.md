# Structured outputs change on Claude Opus 5.6 and Claude Sonnet 5.6

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

The official changelog describes a breaking change: Claude Opus 5.6 and Claude Sonnet 5.6 now use Structured Outputs v2, and the API no longer guarantees that responses match your schema, for both JSON outputs and strict tool calls. When a response cannot match the schema, it ends with a new stop reason `schema_enforcement_failed`; on Amazon Bedrock it temporarily returns a 400 error.

## Practical use

Helps developers using structured outputs or strict tool calls understand the changed API guarantees and handle the new stop reason and the Bedrock 400 error to avoid application crashes.

## Evidence and limitations

Only describes the structured outputs change for these two model versions; the Bedrock 400 error is marked as temporary behavior and may be adjusted later.

[Source](https://claude.com/changelog/structured-outputs-v2)
