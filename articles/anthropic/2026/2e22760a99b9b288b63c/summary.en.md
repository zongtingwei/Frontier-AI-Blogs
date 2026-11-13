---
article_id: 2e22760a99b9b288b63c
source_content_hash: a7147d1592b7fe3d9862cab4a41fa584bb0a1270ca36fca5c4aa3dd2cc6278f3
source_summary_hash: 945156a447b4a19827753701afa3507f9345d7b879bad5aa92a7989d0ca0e7b8
generated_at: '2026-11-13T10:48:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: that handles orchestration, context management, and error recovery
  stays on Anthropic’s infrastructure
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:05+00:00'
  input_hash: ce74a09bb3a6256f3b624536ac9dfaec1b1bfe40c45028cb90e74ca034477cae
---

# New in Claude Managed Agents: self-hosted sandboxes and MCP tunnels

Managed Agents now supports self-hosted sandboxes: tools execute in environments owned by the enterprise or chosen providers, with the enterprise controlling compute, runtime images, and security policies, while orchestration, context management, and error recovery remain on Anthropic's infrastructure. MCP tunnels use a lightweight, enterprise-deployed gateway to establish outbound connections so agents can reach private services without public endpoints or new inbound rules; at the time, sandboxes were in public beta and tunnels in research preview.

## Practical use

Helps enterprises distinguish the deployment boundary between agent orchestration and tool execution and evaluate ways to connect private databases, internal APIs, and custom compute environments.

## Evidence and limitations

Self-hosted sandboxes do not mean the model and full agent system run locally; the provided text does not detail data flows for inference requests and tool results, and no independent security audits or unified performance testing across providers are given.

[Source](https://claude.com/resources/articles/claude-managed-agents-updates)
