---
article_id: 311c790a7f1d0ed5cef6
source_content_hash: a17075df5179d747a336f67ea52fd24f3868b31842ceb9c5cc876240f49d4093
source_summary_hash: 9ddf13bcd1f853dfdecd97cc2397cdf6e811fb4269a3e865296af6106cd35cca
generated_at: '2026-11-16T11:40:09+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: admins can now monitor which URLs are being accessed by referencing
  new logs
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:40:09+00:00'
  input_hash: 65269f1a46497d8794a6d4f3c98813a0103a5ef37b982c64aa86e174dc612aeb
---

# Allowlists and Audit Logs for URLs Accessed by Google Apps Script and Sheets

Google Workspace adds URL access logs and allowlists for external content accessed by Apps Script and Sheets. Admins can review accessed URLs in the audit and investigation tools, then restrict users to approved URLs for Apps Script and Sheets IMPORT functions to strengthen control over data exfiltration.

## Practical use

Administrators can use access logs to identify external data sources and create organization-wide URL allowlists for more granular governance of Apps Script and Sheets access.

## Evidence and limitations

URL access is restricted only after an allowlist is configured; without one, no URLs are restricted. Availability is limited to specified Google Workspace editions, and end users have no separate setting.

[Source](https://workspaceupdates.googleblog.com/2024/07/allowlist-and-audit-logs-for-urls-from-google-sheets-google-apps-script.html)
