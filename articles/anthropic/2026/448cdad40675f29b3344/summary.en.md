---
article_id: 448cdad40675f29b3344
source_content_hash: c1cc9464fe995f4aa44042e3973c518753cf339cfac3b75dbfece3db94a06de6
source_summary_hash: 206ff8126ee07b254ec60cf354acd9271e5cb8c3f52c2f193ed950a2592edc21
generated_at: '2026-12-04T12:17:21+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The Microsoft 365 connector can now write, not just read and search.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:21+00:00'
  input_hash: 770109b3de703a29c90d29bc24e8a69ce837ea0b316656999f07ee8bf4a8b14f
---

# Microsoft 365 Connector Adds Write and Action Tools

The blog introduced write tools for the Microsoft 365 connector in addition to reading and searching. Once enabled, Claude could draft, send, and organize email, manage calendar events, change mailbox settings, and create or update files in OneDrive and SharePoint. Reading and searching remained unchanged, and Teams stayed read-only. Activation required a Microsoft Entra administrator to consent to the updated permission set and an organization administrator to turn on the tools.

## Practical use

It supports evaluation of Claude workflows for email, calendars, mailbox configuration, and cloud file maintenance, with explicit organizational authorization steps.

## Evidence and limitations

Write capabilities required two administrator approvals, and Teams remained read-only. The blog did not assess action accuracy, security, or the risk of erroneous changes.

[Source](https://claude.com/changelog/microsoft-365-connector-write-tools)
