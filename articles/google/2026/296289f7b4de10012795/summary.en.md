---
article_id: 296289f7b4de10012795
source_content_hash: 31768ab63be3d3e151f34e352c50e3ce7b47dd5997dac305cab4c76883e1e2a6
source_summary_hash: d4d8f63f8f88a05f5cb3a4675b019a3d1dfaa0526711577c111378565cc9bc1e
generated_at: '2026-11-16T11:31:44+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This process ensures confidential content is wrapped with customer-managed
  keys before it's imported into Google Workspace.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:45+00:00'
  input_hash: 5dd0b14c44482e0cee9ae3bf2d66598621df6a8b61c0182e1768374de2c70d4e
---

# Client-side encrypted bulk imports through the Drive API reach general availability

The blog announced that client-side encrypted bulk imports through the Drive API had moved from beta to general availability, supporting migration of sensitive files from cloud and on-premises sources into Google Workspace. Content is encrypted with customer-managed keys before import, with the aim of maintaining the client-side encryption model through migration and the document lifecycle; Google provided generalized sample code that customers could customize. The feature was on by default at the time, but administrators or authorized users still needed to call the API, and Drive had no corresponding end-user setting.

## Practical use

This provides a technical reference for moving away from legacy third-party storage and designing bulk file migrations that encrypt content before import.

## Evidence and limitations

Availability applies to client-side encryption customers on Enterprise Plus, Education Standard/Plus, and Frontline Plus. The source provides no test data on migration throughput, file compatibility, or actual deployment outcomes.

[Source](https://workspaceupdates.googleblog.com/2026/05/now-generally-available-bulk-import-using-client-side-encryption-and-the-Drive-API.html)
