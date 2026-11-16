---
article_id: b6077732cd43bfce1ff7
source_content_hash: 39b1930fadd6060537e1fda389b3e75ed89c3b1349b4ca3c83778bcd7fed1c07
source_summary_hash: fb1e98edfd4d953a9c3d7fc79113aaf96458544e7aeee5651232842a10191235
generated_at: '2026-11-16T12:41:24+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: admins can automatically replace the domain name for synced users and
  groups in their Google cloud directory
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:24+00:00'
  input_hash: c0ed63633352581aa3b40cf911e64ca1b2a6dd5e708a5e93bacf27737d197007
---

# Directory Sync Can Replace Domains for Synced Users

Directory Sync lets administrators automatically replace the domain name for synced users and groups in the Google cloud directory with a verified domain in the Google Workspace account. Administrators can apply the change only to newly synced objects or to both new and previously synced objects. The feature is offered as an open beta with no sign-up required.

## Practical use

Useful for organizations whose external-directory domain differs from the domain used in Google Workspace, allowing synchronized users and groups to use the desired cloud-directory domain.

## Evidence and limitations

The feature is an open beta. It requires administrator configuration in the Admin console under Directory Sync, and there is no end-user impact.

[Source](https://workspaceupdates.googleblog.com/2023/06/directory-sync-replace-domain-name.html)
