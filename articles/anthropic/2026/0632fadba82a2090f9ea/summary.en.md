---
article_id: 0632fadba82a2090f9ea
source_content_hash: 55abe3785d43574eafbbd65d062a1d32100665bf829de6381aacf577fd4fbb27
source_summary_hash: 11867b0fb4cfa727b60ece957f99965ebad458dea002af1baf4eb99881a503eb
generated_at: '2026-12-04T12:17:24+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Teams then get access through their existing IdP groups and
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:24+00:00'
  input_hash: 13a928ce23edeadd313204cded16f3d33578d9327b2775e71c53a4fe8999fea1
---

# Enterprises Can Provision Connectors Through Their Identity Provider

The post announced that admins could provision MCP connectors for an entire organization through their identity provider, starting with Okta; a connector required authorization only once, after which teams gained access through existing IdP groups and roles and found it configured when first opening Claude. Admins could also require a connector to connect only through the IdP, keeping personal accounts out of work tools; enterprise-managed authorization was in beta on Team and Enterprise plans and required an access application.

## Practical use

Enterprises could deploy MCP connectors in bulk using existing IdP groups and roles, reducing per-member setup and optionally restricting authorization through personal accounts.

## Evidence and limitations

The beta required an application and initially named only Okta; no support timeline for other identity providers or evidence of effectiveness against real security incidents was provided.

[Source](https://claude.com/changelog/enterprise-managed-authorization-beta)
