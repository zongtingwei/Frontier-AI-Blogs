---
article_id: 6cb38313411a649d5ba9
source_content_hash: 40fa6e2a1e03e638b7901e76b1a0d4ecb4d788813592643410b7cf47fa3df762
source_summary_hash: 65dee4352c3fbcc53b77907832e3775b197713702f8feec23a53a0d28e98d6d8
generated_at: '2026-11-13T10:45:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: WIF replaces static API keys with short-lived, scoped credentials issued
  at request time.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:10+00:00'
  input_hash: 5da81b8df87815e7a4c0deb59cb93e83109445c861fa38b0f2d1b304970cafdd
---

# Secure access to the Claude Platform with Workload Identity Federation

The article announces general availability of Workload Identity Federation (WIF) on the Claude Platform at the time, supporting OIDC-compliant identity providers across all Claude API endpoints. The platform binds external identities to service accounts via federation rules, verifies token claims, and issues short-lived access tokens constrained by account roles, with audit trails of exchanges and requests. Configuration is available via the console or Admin API, and static API keys can coexist with WIF to enable workload-by-workload migration.

## Practical use

Useful for planning passwordless authentication for CI, cloud services, and Kubernetes workloads, and understanding how external identities, service accounts, least privilege, and auditing relate.

## Evidence and limitations

It is a feature release note without token lifetime details, concrete configuration guidance, or security test results. OIDC compatibility does not substitute for correctly configuring federation rules and permission scopes.

[Source](https://claude.com/resources/articles/workload-identity-federation)
