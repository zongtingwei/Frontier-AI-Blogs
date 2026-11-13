# Unlocking the Codex harness: how we built the App Server

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-04

The article explains how the Codex App Server uses bidirectional JSON-RPC to expose a shared agent core, session persistence, authentication configuration, and tool execution to different clients. The protocol models outputs, turns, and persistent threads as Items, Turns, and Threads, supporting streaming progress, approval pauses, and reconnect/resume. The authors compare local apps, web containers, and planned terminal changes, and discuss integration trade-offs among the App Server, MCP, scriptable CLI, and SDK.

## Practical use

Suitable for developers embedding full Codex interactions, helping design event rendering, approvals, session recovery, and client-version compatibility.

## Evidence and limitations

The given text omits some code payloads and command examples, so it cannot serve as complete integration documentation. The terminal client's switch to the App Server and related remote workflows remained planned in the article.

[Source](https://openai.com/index/unlocking-the-codex-harness)
