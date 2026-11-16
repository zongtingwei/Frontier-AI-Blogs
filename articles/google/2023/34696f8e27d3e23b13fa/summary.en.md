---
article_id: 34696f8e27d3e23b13fa
source_content_hash: 0198410a5c49526716c16cd03b2ecdc7f3069b55e48e1f0d547a4db1c94a1063
source_summary_hash: e390280201f1d7a4d4ce02777897ba6285c66ffc72f44fc4f03ab73c8f31506c
generated_at: '2026-11-16T11:44:33+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: any recipient who is not able to receive encrypted messages will be
  denoted with a red chip
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:44:33+00:00'
  input_hash: 6800b13d919b049a0a7e261159f69123fa14b22cd4e76c7f08443fa907ebf902
---

# Gmail Client-Side Encryption Improves Recipient and Attachment Checks

Gmail client-side encryption added two indicators: recipients who cannot receive encrypted messages appear as red chips and must be removed before sending, while encrypted messages are checked for blocked attachment types. If a blocked type is found, Gmail shows a warning banner and prevents the file from being downloaded.

## Practical use

When composing an encrypted email, users can detect incompatible recipients earlier and avoid failed delivery. Recipients can identify attachment types blocked by Gmail before downloading, while administrators can use the behavior to guide organizational setup and user procedures.

## Evidence and limitations

The feature requires client-side encryption to be enabled by an administrator and was limited to Enterprise Plus, Education Plus, and Education Standard. The blog describes Gmail’s file-type blocking and compatibility prompts; it does not claim to provide a complete judgment of an attachment’s safety or maliciousness. Gradual rollout began June 30, 2023.

[Source](https://workspaceupdates.googleblog.com/2023/06/improvements-for-client-side-encryption.html)
