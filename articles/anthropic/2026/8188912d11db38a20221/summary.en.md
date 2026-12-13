---
article_id: 8188912d11db38a20221
source_content_hash: 177ffb67ed1ffc5426b82da0137b2addf3149d380b076c28fbf3798a3c171b27
source_summary_hash: 87eb1bc41da94fb3cd7baeea30d46cf33c798784a49dee9e53e837a1b2b9d903
generated_at: '2026-12-13T12:41:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Admins authorize a connector once, users inherit access through the
  IdP groups and roles they already have
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:58+00:00'
  input_hash: a900210779ec69622dd08b002ae5ec270e50433fd8c4018586bfc722d49b5492
---

# Centrally manage authorization for MCP connectors

Claude introduces Enterprise-managed authorization, letting admins authorize MCP connectors once through an identity provider (Okta at launch), so employees automatically get connector access on first sign-in without individual OAuth grants. Access inherits from IdP groups and roles, applies consistently across Claude chat, Claude Code, and Cowork, and supports shortened token lifetimes and restricting connectors to IdP connections to separate work from personal accounts. Launch connectors include Asana, Atlassian, Canva, Figma, Granola, Linear, and Supabase, alongside an open Enterprise-Managed Authorization extension for MCP; HubSpot, Ramp, and Webflow are deploying it.

## Practical use

Helps enterprise IT and security teams fold MCP connector authorization and revocation into existing identity workflows for zero-effort onboarding, and gives developers an open extension to implement the same standard for their own connectors or identity providers.

## Evidence and limitations

The post states the feature is generally available with added Datadog, Notion, and Slack support, but also describes it as beta for Team and Enterprise plans requiring access requests, so availability status should be read per both statements in the original; Okta is the only launch IdP, and customer quotes are vendor-reported and not independently verified.

[Source](https://claude.com/resources/articles/enterprise-managed-auth)
