---
article_id: af5b60cb989b41001095
source_content_hash: dd7ec9c11d8e6ce0a9b0a0951c9400a647a2b8f1d3a1c7ebf994bd920d2aab32
source_summary_hash: 3c2690a595d4c0396df6786cad92d85d03e3257aa621e8391405e7cfca4df335
generated_at: '2026-11-16T11:42:24+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: support for inviting external participants, including users without
  a Google account
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:24+00:00'
  input_hash: b70e8a7efd88b22019d05255d8149cccbaf7dd4e8d2cdcae52df6af1d7f0ced8
---

# External Participants Can Join Client-Side Encrypted Google Meet Calls

Google Meet client-side encrypted calls began supporting external invitees, including people without Google accounts. Administrators had to enable external access and select the identity provider; guests authenticated through provider-supported methods, and only directly invited participants could join. The blog presented this as an extension of Meet’s client-side encryption privacy and compliance capabilities.

## Practical use

Useful for Enterprise Plus and Education Standard or Plus customers using client-side encrypted Meet who need meetings with external stakeholders, including configuration of IdP, KACLS, and guest access policies.

## Evidence and limitations

At that time, the feature was limited to specified Workspace editions and required administrators to update IdP and KACLS configurations. Authentication methods depended on third-party providers, and the blog reported no security-effectiveness or attendance-scale measurements.

[Source](https://workspaceupdates.googleblog.com/2024/04/external-participants-client-side-encrypted-google-meet-calls.html)
