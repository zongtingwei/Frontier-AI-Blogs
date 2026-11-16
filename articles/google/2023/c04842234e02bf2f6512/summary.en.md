---
article_id: c04842234e02bf2f6512
source_content_hash: 43b8a25b9b7e94b2090de43a559616dafa8198df97b53b7991b0d5ac133e3ff8
source_summary_hash: a4ce3d0c74d081671047560f0fe9b92d83adf29731b8e663cb49f1f4e1d73268
generated_at: '2026-11-16T11:44:59+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: you’ll see all Gmail log events from the Security Investigation Tool
  (SIT) in your Google Workspace logs and reports in BigQuery
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:44:59+00:00'
  input_hash: ff0b189116a71ccdae2d47f55f27eb72ecf2a9cc300aaf0be40dd7ba158f613c
---

# Gmail data from the Security Investigation Tool becomes consistent with BigQuery

Google Workspace moved all Gmail log events from the Security Investigation Tool into Google Workspace logs and reports in BigQuery, creating a consistent audit-data location. The added information includes device types and post-delivery actions such as opening, deleting, clicking links, and downloading attachments. The announcement said this would give administrators a more complete view of Gmail activity in their domain and improve consistency across reporting tools.

## Practical use

Eligible administrators can query Gmail audit events centrally in BigQuery, analyze device and post-delivery activity, and use the newly added columns documented in the schema.

## Evidence and limitations

The update follows standard BigQuery pricing and was limited to Enterprise Essentials, Enterprise Standard, Enterprise Plus, Education Plus, and Education Standard; the other listed editions were excluded. The announcement describes log coverage and consistency, not improved security-detection accuracy.

[Source](https://workspaceupdates.googleblog.com/2023/05/update-gmail-data-security-investigation-tool-bigquery.html)
