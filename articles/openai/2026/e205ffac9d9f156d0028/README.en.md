# Unlocking the Codex harness: how we built the App Server

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-04

OpenAI's blog post introduces the Codex App Server, covering its origins, architecture, and protocol: a bidirectional JSON-RPC API (defaulting to stdio JSONL) between clients and the Codex core, composed of a stdio reader, message handler, thread manager, and core thread. It defines three session primitives—Item, Turn, and Thread—and their lifecycle events (item/started, delta, completed, etc.), and explains how different clients such as the VS Code extension, Codex Web, and CLI/TUI integrate over this protocol, plus the tradeoffs versus other integration approaches like MCP server mode.

## Practical use

Helps developers embed Codex in their own products by explaining the JSON-RPC protocol design, session primitive semantics, and client binding generation (TypeScript/JSON Schema), enabling a choice among App Server, MCP, exec CLI, or TypeScript SDK integrations; its architecture and best practices are also useful when using Codex as a code review tool, SRE agent, or coding assistant.

## Evidence and limitations

The content is OpenAI's official design and integration guidance for its own product, and the protocol is still evolving (a TUI refactor is a planned item). The post provides no quantitative performance data or third-party comparisons; integration experience and protocol stability should be verified against the official repository documentation.

[Source](https://openai.com/index/unlocking-the-codex-harness)
