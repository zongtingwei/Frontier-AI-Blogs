---
article_id: fb8d6fba4eab237908d0
source_content_hash: d345f97d2b1ae1e4bc8c151e9c4251ebdfcc944e6f3b2e370396e388e7711c52
source_summary_hash: 0c17e2780ab19c23b97e6d4c05772b74270d6e007411ab2a413f2f4921644181
generated_at: '2026-11-16T12:44:51+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This allows users to securely collaborate with external partners on
  sensitive Google Drive, Docs, Sheets, and Slides files
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:52+00:00'
  input_hash: 848075a14fe4f62b2bef2818ceb4cdb2397d6eba0ca672c2cc364778a43bef3f
---

# External Users Can Securely Collaborate on Client-Side Encrypted Files

Google is expanding visitor sharing so external users can collaborate on client-side encrypted Drive, Docs, Sheets, and Slides files through PIN-based access. Encryption keys, identity verification, and user permissions continue to provide granular control; administrators must update their IdP/KACLS configurations to allow external participants and determine which third-party identity provider they can use.

## Practical use

Useful for organizations that need to collaborate with external partners on sensitive documents while retaining client-side encryption controls. Administrators can enable client-side encryption at the domain, organizational-unit, or group level.

## Evidence and limitations

The source lists availability only for Enterprise Plus, Education Standard, and Education Plus. External access depends on the required IdP/KACLS and identity-provider configuration, and the source does not describe additional collaboration restrictions.

[Source](https://workspaceupdates.googleblog.com/2024/06/external-users-can-collaborate-on-cse-files.html)
