---
article_id: 3435739612564b244532
source_content_hash: afbb860856a744e5cdddbf6a636c37d90c0e55b09a141ce555f8826c72666634
source_summary_hash: f0feb1774280c1d747dffe4c8f29af90891b5bf6a16509277e201ff8d8f19755
generated_at: '2026-11-16T11:31:54+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The Workspace MCP server allows developers to access a suite of dedicated
  tools to power agents
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:54+00:00'
  input_hash: f856eee63792aa829cd6f8ce89b3d626a142e739a230af4800c219a2ca58c731
---

# Workspace MCP server enters public preview with standardized agent tool tiering

The blog announced a public developer preview of the Workspace MCP server, offering tools for Gmail drafting and reading/writing, Drive files and permissions, Calendar scheduling, Chat messages, and contact profiles. It also introduced standardized usage tiers covering agent tools and Workspace APIs to address risks from access at scale; Google expected fewer than 1% of active developers to need tiers beyond standard usage. The server rollout began on May 1, 2026, with updated quotas initially applying only to new projects and at least 60 days' notice before changes to existing projects.

## Practical use

This can help assess the tools available for connecting agents to email, files, and calendars, and plan quotas and administrator API access controls according to project scale.

## Evidence and limitations

The MCP server was a public developer preview available to all Workspace customers and developers; the fewer-than-1% figure was Google's forecast, not a measured result. The source gives no specific quotas or validation of risk reduction; the CLI and remote MCP integrations are mentioned only as context from an earlier announcement.

[Source](https://workspaceupdates.googleblog.com/2026/05/agent-tools-and-security-updates-for-workspace-developers.html)
