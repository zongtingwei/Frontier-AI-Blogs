---
article_id: be4cb1ccc805e69f6ea6
source_content_hash: 0c5ddc4a1c92bb17fe17e5dd18b39e0d2e6a410f066f8fddb7f7ba741812c84d
source_summary_hash: a51805b4fb8602fe590b8bcd0bdc78158c7e7e51008f7c1e59be46d4ed7c1785
generated_at: '2026-11-16T11:36:45+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: up to 1000 document IDs can be entered in the user interface or API
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:36:45+00:00'
  input_hash: bbb82b0d9476eb1f3846c8f4c8ee95a22a0b64299e55f453bc0c4d302bf493dc
---

# Google Vault adds document ID exports and shared drive filtering options

The blog introduced searching and exporting Drive files by document ID in Google Vault. Administrators could enter up to 1,000 IDs through the interface or API to export specific files within their domain without relying on custodian or document content information. Shared drive scope gained a complete exclusion option alongside options to include directly shared files only when the account was not a drive member, or to include shared drive files; the interface rollout was scheduled to begin on May 19, 2025, with API support following within seven days.

## Practical use

Legal and IT teams could collect investigation materials using known file links or IDs and control more precisely whether shared drive content was included.

## Evidence and limitations

Document ID exports were limited to files within the domain. Interface and API defaults for shared drive inclusion remained unchanged, and older API tags remained compatible. Access depended on the listed Workspace editions or a Vault add-on license, and the article provided no quantitative search efficiency testing.

[Source](https://workspaceupdates.googleblog.com/2025/05/google-vault-search-and-export-updates-for-google-drive.html)
