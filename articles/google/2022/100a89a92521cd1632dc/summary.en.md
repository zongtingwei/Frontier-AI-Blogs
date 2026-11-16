---
article_id: 100a89a92521cd1632dc
source_content_hash: 9035643e708254beb067bc181179c52fbb398f3fe52b62fa8b65cfdb4b6fbe5a
source_summary_hash: d35343d0ef981f5e86caf2d7f6624745b655ea85d1e7995936a2e084cf9ea086
generated_at: '2026-11-16T11:46:41+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: built-in controls ensure key migrations are performed safely
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:41+00:00'
  input_hash: b3d464037fdd85106ebfebe0239b52cb869988f2a8c95c2d6a0462c4910adbd0
---

# Client-side Encryption Adds Key Migration

Key Migration lets admins add key services or change an existing service for Google Workspace Client-side encryption, with backup keys and rollback controls intended to make migrations safer. Admins can assign a new key to an organizational unit or group and migrate content encrypted with the previous key; the blog states that Google cannot access the keys.

## Practical use

Useful for administrators rotating keys, changing key service providers, moving from on-premises to managed services, or managing encrypted content according to organizational policies.

## Evidence and limitations

Available only to Enterprise Plus, Education Standard, and Education Plus customers; the blog describes the product capability and availability at that time, and migrations still require configuration and validation through the Help Center.

[Source](https://workspaceupdates.googleblog.com/2022/11/add-or-migrate-key-services-for-client-side-encryption.html)
