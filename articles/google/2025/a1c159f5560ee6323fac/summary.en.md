---
article_id: a1c159f5560ee6323fac
source_content_hash: a7c840a3ac477148f84679d3b82f3db7b1c87d26730a3ef7389c59980e119307
source_summary_hash: 11f4c6d18c54dccb1403bf6e7a933633f4dbd998b0a652aabd47bf0e0735080f
generated_at: '2026-11-16T11:35:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Admins can use a single setting to apply CAA policies to all OIDC apps
  by default.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:27+00:00'
  input_hash: 645189c06d5cb0f8acdfe12e84900377ce90937412e6d0ec008061a79bdec461
---

# Context-Aware Access policies expand to OpenID Connect apps

The blog explained that administrators could apply Context-Aware Access (CAA) policies to OpenID Connect (OIDC) apps authenticated through Google sign-in, using a single setting to cover all such apps by default and configuring it at the organizational-unit level. Policies controlled access using user identity, location, device security status, and IP address across personal and managed devices; administrators could first assess user impact in monitor mode before enforcing restrictions.

## Practical use

The post provides a configuration reference for managing access conditions across internal and third-party OIDC apps and using monitor mode to estimate the impact on user sign-ins.

## Evidence and limitations

Individual OIDC apps could not receive separate access controls at the time, and coverage should not be generalized to all OAuth apps or all authentication methods. Availability was limited to the Workspace editions listed in the post and Cloud Identity Premium, with an extended rollout beginning August 26, 2025, potentially exceeding 15 days; no security effectiveness evaluation was provided.

[Source](https://workspaceupdates.googleblog.com/2025/08/context-aware-access-openid-connect-apps.html)
