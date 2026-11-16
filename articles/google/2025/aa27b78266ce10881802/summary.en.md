---
article_id: aa27b78266ce10881802
source_content_hash: e0c8c987a4dd0c2704376da2b64232529e59ae69767a387377cb8b9a9804865b
source_summary_hash: ee0e09cc86b472844e11252c842d85f7244e515f90e8b3b9f7d82ec0bc8a3a84
generated_at: '2026-11-16T11:33:45+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Additionally, the Reports API now supports in-depth filtering on resource
  details.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:47+00:00'
  input_hash: 82c4794645f15b59d17331b26980b6e567826af8133d247d5894791abf97a6fb
---

# Google Workspace expands audit log API datasets and filtering

The blog introduced 13 additional audit datasets in the Admin SDK Reports API: Admin data action, Contacts, Assignments, Directory Sync, Profile, Graduation, LDAP, Meet hardware, Takeout, Tasks, Cloud Search, Access evaluation, and Data migration logs. The API also supported filtering by labels and resource details for more granular security incident investigations and data usage analysis; the changes were available to Rapid Release and Scheduled Release domains at the time.

## Practical use

The announcement can inform log collection coverage and help administrators narrow investigations through resource and label filters, using either the Audit and Investigation tool or the Reports API.

## Evidence and limitations

Availability was limited to Google Workspace licenses eligible for audit logs, with specific log availability depending on license type. The post provided no evaluation of investigation outcomes, and there was no end-user setting.

[Source](https://workspaceupdates.googleblog.com/2025/12/google-workspace-audit-log-api.html)
