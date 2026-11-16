---
article_id: 2cfef1733d162f9a87c2
source_content_hash: 35539ecc51c2de8ed237b8b6230c9a105feb12fa18964139ebd20c64f875552d
source_summary_hash: 5363f39c1ac36dbde74d7e33b60eaf0ec6e5bf50ae160ae7d5e9a11499beee0a
generated_at: '2026-11-16T11:47:48+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: admins can now download log event data from the security investigation
  tool to as a .CSV file
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:48+00:00'
  input_hash: 353d39566b30568e10cddf60a7badd51ef6c833fc6a0fa72b62ee5a45b2c0d40
---

# Security Investigation Tool Adds CSV Export

In addition to Google Sheets, administrators can download log-event data from the security investigation tool as a CSV file for analysis outside the tool, with a limit of 100,000 rows. Sharing permissions for exported Sheets follow the domain configuration, so data may be visible to everyone if newly created files are configured for broad sharing.

## Practical use

Useful for sending security logs to offline analysis, scripts, or audit workflows while retaining large event datasets outside the investigation tool.

## Evidence and limitations

CSV exports are limited to 100,000 rows; administrators must review domain sharing settings because exported Sheets may expose data more broadly than intended.

[Source](https://workspaceupdates.googleblog.com/2022/06/csv-exports-for-security-investigation-tool-data.html)
