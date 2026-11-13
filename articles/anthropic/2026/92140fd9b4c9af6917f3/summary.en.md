---
article_id: 92140fd9b4c9af6917f3
source_content_hash: ec5c3c2c2d4b0407d819c71a646e093d47677da3d602d9d1367ab06d92a79bff
source_summary_hash: 1925c7b21c3b68cea13bd6a1d60a5996efb083e06e4c7780c26e4c3e08ceaff2
generated_at: '2026-11-13T10:48:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: group tools around intent, so the agent can accomplish a task in a
  couple of calls
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:03+00:00'
  input_hash: d387cae74721bb236ce083b13d03870dd53de351b999e97b444034799b904f4b
---

# Building agents that reach production systems with MCP

The article compares trade-offs among direct APIs, CLIs, and MCP, arguing remote MCP suits production agents that need cross-client use, authentication, and cloud execution. Engineering advice includes grouping tools by task intent, sandboxed code orchestration for large interfaces, loading tool definitions on demand, and handling tool results programmatically; it also discusses UI, standardized authorization, and skills, and reports context and token savings from internal testing.

## Practical use

Concrete reference for providers designing MCP interfaces and clients controlling context overhead, and for judging when keeping an API or CLI is still the better choice.

## Evidence and limitations

This is architecture advice based on vendor practice; the reported savings — over 85% fewer tokens for tool definitions and about 37% for complex workflows — come from specific tests and do not represent gains for all workloads, and some extensions were still in progress at the time.

[Source](https://claude.com/resources/articles/building-agents-that-reach-production-systems-with-mcp)
