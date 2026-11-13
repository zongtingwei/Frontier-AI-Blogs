# Building intelligent apps for Apple platforms with Claude in the Foundation Models framework

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-08

The article introduces a Swift package supporting the Apple Foundation Models framework, letting apps use the on-device model first for summarization or extraction, then pass typed results to Claude for multi-step reasoning, code generation, and similar tasks. Officially, the package handles streaming output, tool calls, and structured responses back into SwiftUI views; the piece notes support would be available the next day, applies to the listed Apple 27-series operating systems, and requires an Anthropic API key.

## Practical use

Provides an architectural approach to dividing work between on-device models and Claude, especially for developers with existing Swift typed-generation flows needing more complex task capabilities.

## Evidence and limitations

This is a release announcement with usage examples and no performance, cost, or privacy testing; it states 'today' at the start and 'next day' at the end, so it cannot be taken to mean full same-day availability or current applicability.

[Source](https://claude.com/resources/articles/claude-for-foundation-models)
