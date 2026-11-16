---
article_id: 64ccd222c23b4b0aa5ea
source_content_hash: 9873a8382e19293565fbd01f419f38d5104a4f307783f717ec8b0bbf322f0e92
source_summary_hash: b7d7c5cbc7cf8d5706c9946e8b8ed7eb45964516d8d53153dede87c0d2c2de37
generated_at: '2026-11-16T13:13:20+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: These new APIs let you programmatically manage domains for your Google
  Apps account
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:21+00:00'
  input_hash: 8902ec28215ed6741a0a4b1ca61b29bab6fcfbe6322cbaa52107aba25b584edf
---

# New Domain Management APIs in the Admin SDK

The blog introduces domain management APIs in the Admin SDK, allowing enterprise developers and administrators to manage domains in a Google Apps account programmatically. The Customers API can swap the current primary domain with a selected secondary domain, while the Domains API can add or remove domains and add aliases for primary or secondary domains; aliases for secondary domains can only be added through the API. The article also says that users moved to a secondary domain are subject to specific restrictions and can later be renamed through the Users API.

## Practical use

Useful for automating enterprise domain migrations, rebranding, domain changes, and alias management.

## Evidence and limitations

Changing the primary domain imposes restrictions on users moved to the secondary domain, with details left to the Help Center. The source describes API capabilities and launch information but does not explain rollback, validation procedures, or broader compatibility conditions.

[Source](https://workspaceupdates.googleblog.com/2015/10/new-domain-management-features-in-admin.html)
