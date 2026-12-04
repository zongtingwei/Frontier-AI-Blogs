---
article_id: 83dd06968675060dfe63
source_content_hash: 3812eed37317bd369d0136819bb54283d8119f44505d944d49676cacf02f32fe
source_summary_hash: caad10776a81d56f79fa39400bd7fc48870ab79ded9ebb864520a0770761c585
generated_at: '2026-12-04T12:16:56+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: provides HTTP or SSE servers using the same entry shape
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:56+00:00'
  input_hash: 5aa7a65bec7885d86a6c0b7a5ce57f46e6a1df82c0d4aaea0c3497e5bf090fb3
---

# Organizations can standardize MCP servers for Claude Code

Organizations could provide every Claude Code user with the same MCP servers from day one through the `managedMcpServers` managed setting. It supported HTTP or SSE servers using the same entry shape as `.mcp.json`, while entries specifying a command to run were skipped. `allowedMcpServers` governed only servers users added themselves; `deniedMcpServers` was required to keep a managed server off.

## Practical use

It standardizes team tool connections and clearly separates organization-managed, user-added, and explicitly denied server configurations.

## Evidence and limitations

Command-based entries are unsupported, and the announcement provides no complete configuration example, deployment procedure, or details of local user override behavior.

[Source](https://claude.com/changelog/claude-code-managed-mcp-servers)
