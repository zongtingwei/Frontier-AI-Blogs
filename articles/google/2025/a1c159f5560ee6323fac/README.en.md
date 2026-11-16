# Context-Aware Access policies expand to OpenID Connect apps

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-26

The blog explained that administrators could apply Context-Aware Access (CAA) policies to OpenID Connect (OIDC) apps authenticated through Google sign-in, using a single setting to cover all such apps by default and configuring it at the organizational-unit level. Policies controlled access using user identity, location, device security status, and IP address across personal and managed devices; administrators could first assess user impact in monitor mode before enforcing restrictions.

## Practical use

The post provides a configuration reference for managing access conditions across internal and third-party OIDC apps and using monitor mode to estimate the impact on user sign-ins.

## Evidence and limitations

Individual OIDC apps could not receive separate access controls at the time, and coverage should not be generalized to all OAuth apps or all authentication methods. Availability was limited to the Workspace editions listed in the post and Cloud Identity Premium, with an extended rollout beginning August 26, 2025, potentially exceeding 15 days; no security effectiveness evaluation was provided.

[Source](https://workspaceupdates.googleblog.com/2025/08/context-aware-access-openid-connect-apps.html)
