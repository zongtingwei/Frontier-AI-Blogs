# Gemini API Managed Agents Updates: Background Tasks, Remote MCP, and Custom Function Calling

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-07

The blog introduces four new capabilities for Managed Agents in the Gemini API: server-side asynchronous background execution via background: true with status polling; direct connection to remote MCP servers for private databases or internal APIs; custom functions used alongside sandbox built-in tools, where built-in tools execute automatically on the server while custom functions transition to requires_action for client-side execution; and credential refresh by passing an environment_id with a new network configuration while preserving sandbox file state. Examples use the @google/genai JavaScript SDK.

## Practical use

Developers can build long-running asynchronous agent tasks that do not block their applications, mix remote MCP tools with Google Search and code execution, and safely rotate expiring tokens in long-lived tasks.

## Evidence and limitations

Content reflects preview features at publication time (e.g., the antigravity-preview-05-2026 agent); behavior is governed by the official documentation. Examples are JavaScript SDK; Python/cURL require other documentation.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/expanding-managed-agents-gemini-api)
