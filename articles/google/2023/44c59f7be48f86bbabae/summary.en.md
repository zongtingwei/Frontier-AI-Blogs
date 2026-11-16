---
article_id: 44c59f7be48f86bbabae
source_content_hash: c4702a447bfe718483b9d5fdec2328145b308b26c0d4af0fb6c5f2620f4d5ca0
source_summary_hash: 4c5e2a69dc0fe2a984130e52bfba1efd947fd885ab98c3d6d85f7b6f80b9f766
generated_at: '2026-11-16T11:43:05+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When admins select “export linked Drive files”, Vault will look for
  Drive hyperlinks in the body
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:06+00:00'
  input_hash: e3edd5bac9ac19029a7a8bc9fa9a7a3a1dac4bd887253d680eebcbcb13a241c8
---

# Google Vault Can Export Drive Content Hyperlinked in Gmail Messages

The blog says that starting December 8, 2023, Vault administrators could enable “export linked Drive files” when exporting Gmail data. Vault searches the email bodies for Drive hyperlinks and creates a separate export for any linked files, grouped with the corresponding Gmail export in the Exports tab.

## Practical use

This reduces the need for administrators to manually locate and extract Drive files linked from Gmail, supporting retention, search, and export workflows for Workspace data.

## Evidence and limitations

The feature was available only to specified Google Workspace editions with Vault support or a Vault add-on license. The blog describes Drive hyperlinks in message bodies and does not state support for other link types.

[Source](https://workspaceupdates.googleblog.com/2023/12/google-vault-export-hyperlinked-drive-content-from-gmail-messages.html)
