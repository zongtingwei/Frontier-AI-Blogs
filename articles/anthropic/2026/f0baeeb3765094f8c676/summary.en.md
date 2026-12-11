---
article_id: f0baeeb3765094f8c676
source_content_hash: 4aac41e55c9d50cb16a562ba346e6dd183323fb8c8a0fe195dc20bb880f6e7d6
source_summary_hash: 11b8a0312e2f12443df883bcdbc6aaf6f9047f3aebe4a8d007cbf3899bd7e5b9
generated_at: '2026-12-11T03:01:04+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The connector lives on your account, so your Claude Code configuration
  stays the same
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:04+00:00'
  input_hash: 81933b023127b0c562a9a3db13e41c6c7d08614bf44c9778387957ca502dd1b0
---

# Add Remote MCP Connectors from the Terminal

The post introduced adding a remote MCP server to a claude.ai account as a connector by running claude mcp add --web with a name and the server's https:// address. Claude Code usually opens claude.ai in a browser or prints a link for completion. The connector belongs to the account, leaves the Claude Code configuration unchanged, and works in both claude.ai and Claude Code.

## Practical use

This lets users initiate connector setup from the terminal and reuse account-level connectors without configuring both products separately.

## Evidence and limitations

The --web option was available to users signed in with claude.ai on Pro, Max, Ultra, Team, and Enterprise plans in eligible setups. On Team and Enterprise plans, users could connect servers their organization had added, while Owners could add others.

[Source](https://claude.com/changelog/add-connectors-from-your-terminal)
