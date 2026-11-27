---
article_id: d6dec39eb04e2cc1a06e
source_content_hash: de882834b6619660f9d814d2f87395e6be114c635ff7c941c1a9ce34a6cae441
source_summary_hash: 74ae3360ce48bb0ff7d3a270cb087dab04bd7d6bdc53f36670c1b049d8563c36
generated_at: '2026-11-27T02:36:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: two Google-managed ways to connect AI agents to Workspace without custom
  integration code
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-27T02:37:39+00:00'
  input_hash: 2a5f3761e5f12b33a40a7009d4f3135c20c642aaa29fdcf9530bb38f94345462
---

# Google Workspace MCP servers, CLI generally available, with standardized API usage tiers

Google announced general availability of Google Workspace MCP servers and an official Workspace CLI, giving AI agents connectivity across Gmail, Drive, Docs, Sheets, Calendar and other products without custom integration code, while reducing token costs and latency. Standardized usage tiers were also introduced: the Standard tier is free, the Scaled tier offers higher quotas, and over 99% of active developers fall within Standard and are unaffected. From February 1, 2027, AI agents must access data via MCP or CLI, Scaled-tier billing starts April 1, 2027, and the release includes admin console agent access controls, human-in-the-loop confirmations, DLP, and audit logs.

## Practical use

Developers can use this to plan their migration timeline from REST APIs to MCP or CLI and check whether project usage exceeds Standard quotas; admins can learn how to configure agent access, confirmation rules, and audit logs in the Admin console.

## Evidence and limitations

The information reflects plans and timelines as of the official blog's publication; feature scope, quotas, and billing details may change with later updates. Tier changes for data access mechanisms beyond the products covered here are not yet complete.

[Source](https://workspaceupdates.googleblog.com/2026/11/mcp-servers-cli-standardized-usage-tiers-now-available.html)
