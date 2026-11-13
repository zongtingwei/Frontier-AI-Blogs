---
article_id: a77fbeed543590db549a
source_content_hash: 2ffdef7c1379669c94de2860863df957bc78abb11603945ce0145d1727e54fab
source_summary_hash: 4602d62d4ab7fe21e454fe171dad3795906648d8c1f8c755a3c8a86f3c94341e
generated_at: '2026-11-13T10:47:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the package handles streaming, tool calls, and structured responses
  back into your SwiftUI view.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:06+00:00'
  input_hash: be9bf170115c7b9cfb5be7b4e932f03453fc01feb19ae73ababd60e73f2d0c66
---

# Building intelligent apps for Apple platforms with Claude in the Foundation Models framework

The article introduces a Swift package supporting the Apple Foundation Models framework, letting apps use the on-device model first for summarization or extraction, then pass typed results to Claude for multi-step reasoning, code generation, and similar tasks. Officially, the package handles streaming output, tool calls, and structured responses back into SwiftUI views; the piece notes support would be available the next day, applies to the listed Apple 27-series operating systems, and requires an Anthropic API key.

## Practical use

Provides an architectural approach to dividing work between on-device models and Claude, especially for developers with existing Swift typed-generation flows needing more complex task capabilities.

## Evidence and limitations

This is a release announcement with usage examples and no performance, cost, or privacy testing; it states 'today' at the start and 'next day' at the end, so it cannot be taken to mean full same-day availability or current applicability.

[Source](https://claude.com/resources/articles/claude-for-foundation-models)
