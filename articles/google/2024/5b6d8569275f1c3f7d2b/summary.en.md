---
article_id: 5b6d8569275f1c3f7d2b
source_content_hash: eef032c23fb88326b202d6c8a14cdd036b36c89e8775bb899856761b0d5d3002
source_summary_hash: 39259bf1b36931bba6ba74823780d9714375f982854f33745584c4aa8de78a52
generated_at: '2026-11-16T11:40:10+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Previously, download activity for files triggered by the use of Google
  Workspace APIs was not visible
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:40:10+00:00'
  input_hash: 749ee9ce32f2da9c4499ed79c5bcdacec922931f494fbd2a70a5fd178e3b5c5f
---

# Audit logs added for API-based Drive download actions

The blog adds records for Drive file downloads triggered by Google Workspace APIs to the security investigation tool and audit and investigation tool. Previously, these downloads did not appear as Drive log events; the added records expand administrators’ ability to identify and triage security and privacy issues.

## Practical use

Administrators can search for API-driven download events in the investigation tools, trace user activity, and handle security or privacy incidents. The feature is on by default.

## Evidence and limitations

Search scope depends on the Workspace edition, administrator privileges, and data source. The post says searches can cover all users, subject to those other restrictions.

[Source](https://workspaceupdates.googleblog.com/2024/05/audit-logs-for-API-based-actions.html)
