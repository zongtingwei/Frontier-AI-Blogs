---
article_id: db2b47e2bd9fe2847706
source_content_hash: 26d6b2c107892c107ce0333befe66a69148eee6e71564b303ec070580c15e1e8
source_summary_hash: 7c902f7b2074b643c654b8a57e4fe18d2bc54ee2534cbc9f147e9ebbf327b1d2
generated_at: '2026-11-16T13:13:09+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Service accounts can now have direct access to Groups APIs without
  needing
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:09+00:00'
  input_hash: 67db3401d7c7553efa15d56f235cc433ebaec87ed88b299298b15f2029171dde
---

# Service Accounts Can Use Google Groups APIs Without Domain-Wide Delegation

The blog announced that service accounts could directly access the Groups APIs without domain-wide delegation or administrator impersonation. Admins could assign an administrator role through the Admin SDK Roles API or Admin console, then manage groups at the customer level through the Admin SDK Groups API and Cloud Identity Groups API. A service account could also manage groups through the Cloud Identity Groups API with a group owner or group manager role, where the manager role was non-administrative. Audit logs would accurately identify the service account as the actor.

## Practical use

Developers could use service accounts to automate group administration and connect business applications while reducing overly broad privileges and ambiguous audit records.

## Evidence and limitations

The service account still required appropriate role configuration. The announcement described G Suite-era API capabilities and did not mean every workflow required no additional permissions.

[Source](https://workspaceupdates.googleblog.com/2020/08/use-service-accounts-google-groups-without-domain-wide-delegation.html)
