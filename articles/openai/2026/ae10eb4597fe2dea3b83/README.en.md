# Unrolling the Codex agent loop

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-23

The article explains how Codex coordinates user, model, and tools via an agent loop: organizing instructions and environment context, requesting reasoning through the Responses API, and appending tool results to the context until the model returns a message ending the turn. It further covers role priority, streaming events, the relationship between stateless requests and zero data retention, improving cache hit rates by keeping prompt prefixes consistent, and managing the context window through conversation compaction.

## Practical use

A practical reference for building software agents on context organization, tool calling, and performance optimization, especially for debugging cache invalidation caused by config changes or tool ordering.

## Evidence and limitations

The content describes Codex's implementation at the time, with no independent performance benchmarks; the article notes the Codex sandbox only constrains its bundled shell tool, and MCP tools require their own safeguards.

[Source](https://openai.com/index/unrolling-the-codex-agent-loop)
