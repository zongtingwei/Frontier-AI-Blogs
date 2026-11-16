---
article_id: 037799326f5351009dc5
source_content_hash: 3284741440dc2e458c18fb3b38054023299d5fc2b955834d6b078bc1bb5958c7
source_summary_hash: df25ae68c1bf9ed171e0b8b1f4540a57d3edda578d1e06e42b68dfff0bb45fe9
generated_at: '2026-11-16T11:35:10+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Specifically, we are enhancing Chat event logs to add Chat app related
  events.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:15+00:00'
  input_hash: 6c3c751103bccb408186949820d106907f208fb19f2e80a72c05996672ed1844
---

# Google Chat adds app event logs and usage insights

The blog introduced app-related events in Chat event logs, helping administrators see which apps were added to which spaces, apps added in a particular space, removal records and who performed them, and popular apps across the organization. Logs were collected by default and could at the time be accessed through the Reports API or exported to BigQuery for queries and visualizations; the post showed a Looker chart built from exported data. Access through the Security Investigation Tool was still described as coming soon, with no action required from end users.

## Practical use

Supports mapping apps to spaces, tracing app removals, and building reports on app adoption within an organization.

## Evidence and limitations

The Reports API was available to all Workspace customers. BigQuery access was limited to Frontline Standard and Plus, Enterprise Standard and Plus, Education Standard and Plus, and Enterprise Essentials Plus. Announced future SIT access also included Cloud Identity Premium; the post did not define the specific metric for app popularity.

[Source](https://workspaceupdates.googleblog.com/2025/10/more-insight-chat-app-usage-logs.html)
