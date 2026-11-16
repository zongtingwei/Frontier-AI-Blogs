---
article_id: 8148df7a961712398922
source_content_hash: d266013e370b683237bf02af14f859ecb1985dbcff44ad7e09d4ccfd452d6da9
source_summary_hash: 15f546bfa166dcc0917665e763ad95457141f42590217ff22041d20085e5d91d
generated_at: '2026-11-16T11:34:02+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: OIDC is a modern authentication layer built on top of the OAuth 2.0
  protocol
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:03+00:00'
  input_hash: 53425a198c0b96549ad3a10ef01b616173e5a799a62b4e0d60d0b1df68ef1d55
---

# Custom OpenID Connect profiles for single sign-on become generally available

The blog announced general availability of single sign-on with custom OpenID Connect (OIDC) profiles, allowing administrators to configure authentication through a third-party identity provider with Google acting as the service provider. Previously, the only supported OIDC option alongside SAML was a preconfigured Microsoft Entra ID profile; the update expanded identity integration options, was off by default, and allowed administrators to assign profiles to user groups or organizational units.

## Practical use

Provides configuration guidance for organizations evaluating single sign-on between third-party identity providers and Google services, including assignment by group or organizational unit.

## Evidence and limitations

At the time, availability covered Workspace customers except Essentials Starter and Workspace Individual, as well as Cloud Identity and Cloud Identity Premium. There was no end-user setting, and the post provided no provider-specific compatibility tests or comparative security results.

[Source](https://workspaceupdates.googleblog.com/2025/11/single-sign-on-with-custom-openid.html)
