---
article_id: 895529fb3964941c5d09
source_content_hash: 416c73e77966ed1dbb4564429e90d7e5de463a441f8b400f24182cc6c8d83340
source_summary_hash: 53b476279ce2b0107c99745e43707d0da47fc17aae960d1bffe520565b79b7e2
generated_at: '2026-11-16T11:51:47+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: allow admins and end users who are group owners to restrict group memberships
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:51:47+00:00'
  input_hash: 749d26c8c68b1bb58b8ac55b17258b51107b334e2ba9f79eca6dbb39ccf5c081
---

# Configure Member Restrictions for Groups, Now Generally Available

The blog announces general availability of group member restrictions that were previously in open beta. Administrators and group owners or managers can restrict membership to internal or external members and limit member types such as service accounts, users, or other groups. The Cloud Identity Groups Memberships API can be used to inspect membership state and identify violations.

## Practical use

It is useful for enforcing membership boundaries on sensitive groups and checking existing memberships against organizational rules through the API.

## Evidence and limitations

The feature is available only to Enterprise Standard, Enterprise Plus, Education Plus, and Cloud Identity Premium customers; the other listed editions are excluded. The blog does not explain automatic remediation of violations or audit outcomes.

[Source](https://workspaceupdates.googleblog.com/2021/12/configure-member-restrictions-for-groups.html)
