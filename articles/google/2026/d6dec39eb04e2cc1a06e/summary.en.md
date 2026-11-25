---
article_id: d6dec39eb04e2cc1a06e
source_content_hash: f15d0e6be33b94a1dec8f9cceccead244e9269c4177966f12661d290d8b97848
source_summary_hash: 521bfbdc99c28ee22f0ba027696c8afff359363b4e3a44ee195191ac58cb5248
generated_at: '2026-11-25T00:58:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Workspace APIs and MCP servers to give large-scale and AI tool developers
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-25T00:59:04+00:00'
  input_hash: 33f88879d4ca12cc925268844e39e35cd3bb84d4d90c775f17f83a9947b600ce
---

# Google Workspace ships MCP servers, CLI, standardized usage tiers, and admin policies

Google announced that Workspace MCP servers and an official Workspace CLI are generally available, giving AI agents a managed way to connect to Gmail, Drive, Docs, Sheets, and other apps; these differ from the traditional REST API to reduce token cost and latency. Two usage tiers are introduced — Standard (free limits) and Scaled (higher quotas) — with billing for usage exceeding the daily free allowance starting April 1, 2027, and AI agents required to access data via MCP rather than REST API from February 1, 2027. A Workspace AI Tools Addendum and admin controls (OAuth identification, human confirmation, DLP, audit logs) support organization-level governance of agent access.

## Practical use

Developers can use this to plan migration timelines from REST API to MCP, and admins can learn how to configure agent access, human-in-the-loop confirmation rules, and audit logs in the Admin console; projects exceeding Standard limits need to be marked as internal or moved to the Scaled tier before the deadline.

## Evidence and limitations

This summary is based only on the blog announcement; feature availability, quota figures, and enforcement dates should be confirmed against official documentation. Gmail, Drive, and Calendar come first, with tier changes for other data access mechanisms rolling out over the coming months.

[Source](https://workspaceupdates.googleblog.com/2026/11/mcp-servers-cli-standardized-usage-tiers-now-available.html)
