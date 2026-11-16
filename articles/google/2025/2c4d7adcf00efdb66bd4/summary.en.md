---
article_id: 2c4d7adcf00efdb66bd4
source_content_hash: 1b80df5b75cef5eaca7a9eb53bb11416f802471399a174eb6faccfc838caec8c
source_summary_hash: 65fd4a4407a08e4ea057da8274aec3036764f0af07c80a080f408b7d90f9eb5a
generated_at: '2026-11-16T11:35:41+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: which will indicate whether standard cloud encryption or client-side
  encryption was used for a call endpoint.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:43+00:00'
  input_hash: 42edd574e07022a44227761e3c8f80484f6084765993fb2364bc69ceb761e9e6
---

# Google Meet logs add encryption type for call endpoints

The blog introduced an encryption_type field in Google Meet log events to distinguish standard cloud encryption from client-side encryption at a call endpoint; administrators could also retrieve the values cloud_encryption or cse_encryption through the Admin Reports SDK API. The update was rolling out to Rapid Release and Scheduled Release domains at the time, with access through the audit and investigation tool for all Workspace customers and through the security investigation tool for select customers.

## Practical use

Administrators could inspect the recorded encryption type for individual call endpoints and include the field in audit queries or reports through the API.

## Evidence and limitations

The update adds log visibility; the source does not state that it changes encryption settings or enforces client-side encryption, nor does it specify historical log backfilling or a completion date. The security investigation tool was limited to select Workspace customers.

[Source](https://workspaceupdates.googleblog.com/2025/08/meet-cse-audit-log-encryption-type.html)
