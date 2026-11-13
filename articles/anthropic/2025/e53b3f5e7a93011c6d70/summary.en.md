---
article_id: e53b3f5e7a93011c6d70
source_content_hash: 630bce7ec013ce6f3557b9de4513eb7933c083793ec96bdc320c2fa3565a7e84
source_summary_hash: 448e0033197c19129e54555d9e37bf95ff85ae528ac8c53041f5f97fefb13d37
generated_at: '2026-11-13T10:49:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude generates a targeted search query, retrieves relevant results,
  analyzes them for key information
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:10+00:00'
  input_hash: f87d83942676f8ba0286b9a82419693b24093e348989b6ff28dd7426197d65a6
---

# Introducing web search on the Anthropic API

The article introduces the web search tool then added to the Anthropic API: Claude decides whether to search, generates queries, analyzes results, and cites sources, and can search repeatedly to deepen answers. Developers can control usage via max_uses, organizations can set domain allow/block lists, and search permissions are centrally managed. It also covers search use in Claude Code, supported models and billing at the time, plus a later update adding a web fetch tool.

## Practical use

Provides a reference for applications needing recent documents, market data, or industry material, showing how to weigh query budgets, source traceability, and domain access controls together.

## Evidence and limitations

Citations aid verification but do not guarantee answer correctness; finance and law content is illustrative, customer quotes lack systematic evaluation, and web fetch was a later update rather than a launch feature.

[Source](https://claude.com/resources/articles/web-search-api)
