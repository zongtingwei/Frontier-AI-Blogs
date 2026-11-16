# Risk-Based Reauthentication Strengthens Admin Console Protection

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-10-24

The blog extended Admin console protection beyond its existing hourly reauthentication by adding signals that detect possible cookie-theft sessions. When a risky session is detected, the system may require extra challenges such as a mobile notification or security key; after successful verification, the user returns to the original admin page, and the challenge attempts are recorded as Admin log events.

## Practical use

This adds session-hijacking protection for administrators and creates logs that can support later investigation.

## Evidence and limitations

At the time, the protection was enabled by default for all Google Workspace and legacy G Suite Basic and Business customers. The blog provided no quantitative measurements of false positives, interception rates, or security effectiveness. Administrators could temporarily disable login challenges, but the blog recommended doing so only after credibly confirming the user's identity.

[Source](https://workspaceupdates.googleblog.com/2022/10/stronger-admin-console-protection.html)
