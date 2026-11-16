# Default context-aware access policies for SAML applications

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-14

The blog introduced a global context-aware access (CAA) policy for organizational SAML applications that automatically covers apps without individually assigned policies, while existing application-level policies retain precedence. Default policies support Monitor and Active modes, enforcement-event audit logs, and remediation messages for users; the feature itself was off by default and required activation at the organizational-unit or group level, with both release tracks announced as available at the time.

## Practical use

Provides a common access baseline for managing SAML applications at scale while preserving application-level exceptions. Administrators can use monitoring and audit logs to phase in policies.

## Evidence and limitations

Configuration is administrator-only and eligibility covers Enterprise Standard/Plus, Education Standard/Plus, Frontline Standard/Plus, Enterprise Essentials Plus, and Cloud Identity Premium. A default policy does not mean the feature is automatically enabled, and the source provides no measured security outcomes.

[Source](https://workspaceupdates.googleblog.com/2026/05/default-CAA-for-SAML.html)
