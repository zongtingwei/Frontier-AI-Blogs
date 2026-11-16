---
article_id: ecda44a79d6b631e38c2
source_content_hash: 4e81454fda3031a06bd56eaa93a07a89ca196e16f4ed5b4d1b4ae022fde8279f
source_summary_hash: c31c81599668068a636721f0a30b63fc19e599e8bd0fa659e9a1bb943ad4f252
generated_at: '2026-11-16T11:08:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: you call a single endpoint and Gemini handles reasoning, code execution,
  package installation
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:08:05+00:00'
  input_hash: f34d8d3b2cdabb8184364f23bd265561718b0259a050207e89c3a14c3b88a550
---

# Gemini API Managed Agents Updates: Background Tasks, Remote MCP, and Custom Function Calling

The blog introduces four new capabilities for Managed Agents in the Gemini API: server-side asynchronous background execution via background: true with status polling; direct connection to remote MCP servers for private databases or internal APIs; custom functions used alongside sandbox built-in tools, where built-in tools execute automatically on the server while custom functions transition to requires_action for client-side execution; and credential refresh by passing an environment_id with a new network configuration while preserving sandbox file state. Examples use the @google/genai JavaScript SDK.

## Practical use

Developers can build long-running asynchronous agent tasks that do not block their applications, mix remote MCP tools with Google Search and code execution, and safely rotate expiring tokens in long-lived tasks.

## Evidence and limitations

Content reflects preview features at publication time (e.g., the antigravity-preview-05-2026 agent); behavior is governed by the official documentation. Examples are JavaScript SDK; Python/cURL require other documentation.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/expanding-managed-agents-gemini-api)
