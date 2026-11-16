---
article_id: f6715a578fe3304f71c6
source_content_hash: c87e117aeea648e77f821efa8df5aa736df723f1e8a83d949358705a08b995cb
source_summary_hash: 95e682ed43468f3f4151968bda43b6828216093700a71bca69702bfffa018d63
generated_at: '2026-11-16T12:44:22+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re adding group level controls that will allow admins to restrict
  group memberships
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:22+00:00'
  input_hash: 8666695ae162cd556260be4c5526e8f2529f5e33ac35d25a430e5921518565a5
---

# Configure Member Restrictions for Groups in Open Beta

The blog introduced group-level membership restrictions based on internal or external status and member type, including service accounts, users, and groups. Existing violations are indicated with suggested actions, and future changes that violate a restriction are blocked; applied restrictions cannot be removed, though they can be tightened further.

## Practical use

This was useful for keeping groups within required identity or organizational boundaries and reducing accidental inclusion of service accounts or external members.

## Evidence and limitations

The feature was an open beta. It was limited to Enterprise Plus, Enterprise Standard, Education Plus, and Cloud Identity Premium, and applied restrictions could not be loosened or removed.

[Source](https://workspaceupdates.googleblog.com/2021/10/membership-restrictions-google-groups-.html)
