---
article_id: cad8f7fc166324f03f8c
source_content_hash: efa1d99daa69024bdcdfbd1e15599e6fbcb6725570d46742a5b64e7e5a4f6394
source_summary_hash: 520a2256a530a59fcdac4f4b8b845bf51ffa541cc50680d8e44e9b4718c1c9b2
generated_at: '2026-11-16T12:49:59+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Vault will retain, preserve, search and export confidential mode messages
  as per the details below
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:50:00+00:00'
  input_hash: 30238bf1f84d6b4a61ba3427d940f5c3af2dd97f81f23e8e9d168cc7f49bf4d5
---

# Vault Support for Gmail Confidential Messages and Jamboard Files

Google Vault added retention, preservation, search, and export support for Gmail confidential-mode messages and Jamboard files stored in Google Drive. Confidential messages sent by organizational users remained fully manageable even after expiration or revoked access; for external senders, Vault could manage only headers and subjects, not message content or attachments.

## Practical use

Admins could include both content types in retention and eDiscovery workflows, apply Drive retention rules and holds to Jamboard files, and search them with the type:jam operator.

## Evidence and limitations

Gmail confidential mode was a G Suite beta at the time. Content and attachments from external confidential messages could not be searched or exported, and availability was limited to specified G Suite editions or Vault add-on licenses.

[Source](https://workspaceupdates.googleblog.com/2019/03/use-vault-for-gmail-confidential-and-jamboard.html)
