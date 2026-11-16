---
article_id: 50007c0cab562d605a7b
source_content_hash: 7fb7448befb89de8d4b93be211f8d5a904b5e94010fd9756554e21ccff2a5129
source_summary_hash: c25959c4ffa33bbbf8279f81a7845f9c83a0481f7428440803f3f13faa90fa50
generated_at: '2026-11-16T11:38:56+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we've enhanced Drive Inventory Reporting to include more detailed permission
  information for files and folders
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:56+00:00'
  input_hash: df7be3f81bcf8662820d9a9b6c3bda5d660fcfef532747bf0fc9314e2db07663
---

# Google Drive Inventory Reporting Adds Detailed My Drive Permissions

The blog introduced expanded permission information in Drive Inventory Reporting: its BigQuery-based file metadata reports gained detailed permissions for My Drive files and folders. Administrators could examine three fields consistently across shared drive and My Drive files: whether a permission was inherited, the permission type, and the user’s primary role. The update was available to both Rapid and Scheduled Release domains at the time and required no end-user action.

## Practical use

The fields provide consistent data for administrators reviewing permission inheritance, user roles, and access configurations across storage areas, supporting access-risk identification and compliance reviews.

## Evidence and limitations

Report generation was restricted to Enterprise Standard and Plus, Education Standard and Plus, Enterprise Essentials Plus, and Cloud Identity Premium; end users included in reports were not restricted by edition. The article described fields and eligibility, without demonstrating automatic detection of every risk or guaranteed compliance.

[Source](https://workspaceupdates.googleblog.com/2025/02/google-drive-inventory-reporting-richer-insights.html)
