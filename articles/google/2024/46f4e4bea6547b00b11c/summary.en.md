---
article_id: 46f4e4bea6547b00b11c
source_content_hash: e055a591060d8f109867830a66a01c68cfae92924cab1beaf985d8b927b0f076
source_summary_hash: 1d6291240353d041d7ab4065ab654addbbf583b555eeecc5e17bc4c2bd2f845b
generated_at: '2026-11-16T12:44:47+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This change gives administrators more granular delegation of group
  admin responsibilities
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:47+00:00'
  input_hash: b12403c3783a81e745b4ed436eecd6b87fabbba6569798c56ecdcb38928566e4
---

# More Granular Groups Admin Permissions by Group Type

The blog introduces the ability to assign the Groups Admin role separately for security groups or non-security groups. Previously, the role provided access to every group in an organization; the change enables more granular delegation and limits access to sensitive groups to administrators who need it. The feature is in open beta and requires no additional sign-up.

## Practical use

Administrators can designate groups as security groups through the Admin Console or Cloud Identity Groups API, then manage them through the available administration interfaces or APIs.

## Evidence and limitations

The open beta is available to Enterprise Standard, Enterprise Plus, Education Plus, and Education Standard customers. End users have no action to take.

[Source](https://workspaceupdates.googleblog.com/2024/02/provision-groups-admin-role-for-specific-group-types-open-beta.html)
