---
article_id: 52ae078c13523626d0f9
source_content_hash: ec78f758b0848120d8ca51d9b4c16f8297663515673e45c8296c0305fce3f5bf
source_summary_hash: 07d6194a79452de36247e6b3b857462ae2976da50c1bfffc9fc1f3fc0027dbb6
generated_at: '2026-11-16T12:45:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: These logs are available in the control panel under the Reports tab.
  Logging is disabled by default
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:39+00:00'
  input_hash: 2ac5110e1dd23a0ff83ac2bf16f683d6fcd72d7224a5dc493fe5a08ef92eed50
---

# Google Docs Audit Logs in the Control Panel

The blog introduces the Docs audit log, allowing administrators to see when users viewed or edited a document. Logs are available in the control panel under the Reports tab. Logging is disabled by default and must be enabled in the Drive and Docs settings. Changes made by APIs, and views/edits to publicly accessible documents that require no authentication, are not logged.

## Practical use

Helps administrators evaluate and enable document access auditing for compliance or security scenarios, while clarifying two cases that are not recorded to set expectations for audit coverage.

## Evidence and limitations

Has explicit logging blind spots: API changes and anonymous views/edits of public documents are not logged. Limited to Google Apps and its Business, Government, and Education editions, reflecting the 2013 state.

[Source](https://workspaceupdates.googleblog.com/2013/01/google-docs-audit-logs-in-control-panel.html)
