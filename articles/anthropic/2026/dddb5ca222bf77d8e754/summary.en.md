---
article_id: dddb5ca222bf77d8e754
source_content_hash: 34c7c792bf0387d7fdb5152697b83e8e2c53121036ff2d257d5d0dc0f5731397
source_summary_hash: 5312ec37183d1b36b3e4c8970b8f99c6d6d442e255b1e6f1df3a1b19289d89f0
generated_at: '2026-12-04T12:16:33+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: add a tool, change its schema, or move a server tool
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:33+00:00'
  input_hash: 0549eec6fa3cdcbca9e6dd158cd084e373a570f2ca1ac944493cc307e4895448
---

# Change Tool Definitions Mid-Conversation Without Losing Cache

Users could add a tool, change its schema, or move a server tool to a newer version partway through a conversation without invalidating the prompt cache. A `tool_addition` block in a mid-conversation system message could carry the full definition, allowing a long-running agent to retain savings from everything already cached.

## Practical use

This supports agents that need to change tool capabilities during an ongoing session without losing existing prompt-cache savings.

## Evidence and limitations

The feature was in beta on the Claude API with the `inline-tools-2026-09-15` header. With the MCP connector's `mcp-client-2026-09-15` header as well, the definition could be an MCP toolset.

[Source](https://claude.com/changelog/tools-in-mid-conversation-system-messages)
