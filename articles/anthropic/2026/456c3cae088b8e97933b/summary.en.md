---
article_id: 456c3cae088b8e97933b
source_content_hash: ddd172847436eac23760a2d153d61e751af1b6a3e7af62101cb0a326cc060560
source_summary_hash: 43e49749575cae27e241108a2071ad853b89e6880eee465c34ecc5f875d4fcca
generated_at: '2026-12-04T12:17:29+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: without opening inbound ports or exposing services to the public internet
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:29+00:00'
  input_hash: 3352b841400b356903974652fcce21396f3328885c7dba6cdaea8e7b47ae7430
---

# MCP Tunnels Available as a Research Preview

The changelog states that MCP tunnels were available as a research preview, connecting Claude to MCP servers inside a private network without opening inbound ports or exposing services to the public internet. Agents could reach internal systems while those services remained within the enterprise boundary; organization admins managed tunnels in the Claude Console, and access had to be requested.

## Practical use

This provides a way for agents to access internal MCP services without inbound ports or public internet exposure.

## Evidence and limitations

It was a research preview requiring an access request; deployment details, performance results, and independent security validation are not provided.

[Source](https://claude.com/changelog/mcp-tunnels-research-preview)
