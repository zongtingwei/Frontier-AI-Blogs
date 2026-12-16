---
article_id: e205ffac9d9f156d0028
source_content_hash: cb9108a5cc3e5c709168fc342cf1bd4a0c3d088ee6a0a6f6d9c9577a5502b3c6
source_summary_hash: 920ec9f6b8b5a72c2e0a76310e407857a08052a22e769fc33941cf58a7f89e6c
generated_at: '2026-12-16T03:47:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The App Server is both the JSON-RPC protocol between the client and
  the server
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:09+00:00'
  input_hash: 6c3e07cd97ea324a91061ee5893ef0419e7e7db57341a1ba0bd3dcf9a109918a
---

# Unlocking the Codex harness: how we built the App Server

OpenAI's blog post introduces the Codex App Server, covering its origins, architecture, and protocol: a bidirectional JSON-RPC API (defaulting to stdio JSONL) between clients and the Codex core, composed of a stdio reader, message handler, thread manager, and core thread. It defines three session primitives—Item, Turn, and Thread—and their lifecycle events (item/started, delta, completed, etc.), and explains how different clients such as the VS Code extension, Codex Web, and CLI/TUI integrate over this protocol, plus the tradeoffs versus other integration approaches like MCP server mode.

## Practical use

Helps developers embed Codex in their own products by explaining the JSON-RPC protocol design, session primitive semantics, and client binding generation (TypeScript/JSON Schema), enabling a choice among App Server, MCP, exec CLI, or TypeScript SDK integrations; its architecture and best practices are also useful when using Codex as a code review tool, SRE agent, or coding assistant.

## Evidence and limitations

The content is OpenAI's official design and integration guidance for its own product, and the protocol is still evolving (a TUI refactor is a planned item). The post provides no quantitative performance data or third-party comparisons; integration experience and protocol stability should be verified against the official repository documentation.

[Source](https://openai.com/index/unlocking-the-codex-harness)
