---
article_id: b80f29925b7cad8c1ee0
source_content_hash: 2af777a7d05bb1f1a87839e8ebe58ab98d540dc2be7d73990657f7b67782dc66
source_summary_hash: ba37ffd7f2e66dd6e66d8e03c733467551672ec196419b496abb4cb234a39ca9
generated_at: '2026-11-16T11:35:04+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: users can bypass manual file downloads and uploads and export data
  from ServiceNow directly into Sheets.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:10+00:00'
  input_hash: 85b26a8ad06b626ad31fb03b2fb0d03015cd28763d125fed625aa876777a1d3d
---

# ServiceNow integrates support with Google Chat and data exports with Sheets

The blog introduced ServiceNow integrations with Google Chat and Sheets. Users could interact with Virtual Agent in natural language in Chat, receive automated support, and transfer to a human support agent within the same chat window. The Sheets integration exported data directly from ServiceNow lists without manual file downloads and uploads; Google reported both integrations were already available to all Workspace customers, Individual subscribers, and personal Google account users.

## Practical use

Support teams could handle service requests in Chat, while business users could export ServiceNow data directly to Sheets for organization and visualization.

## Evidence and limitations

The Chat integration required administrator installation and ServiceNow Yokohama patch 6 or later. The Sheets integration required authentication configuration by a ServiceNow administrator; users needed to authenticate on their first export and after their authentication session expired. The source provided no quantitative evaluation of efficiency gains.

[Source](https://workspaceupdates.googleblog.com/2025/08/servicenow-google-chat-google-sheets.html)
