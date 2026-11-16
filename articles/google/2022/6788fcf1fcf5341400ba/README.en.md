# Stronger Verification for Sensitive Google Workspace Account Actions

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-08-09

The blog introduces a “Verify it’s You” challenge for high-risk account actions. Google evaluates the session performing the action and, if it is considered risky, requires a trusted second factor such as a 2-step verification code; challenge attempts are logged as audit events for administrator investigation.

## Practical use

The mechanism can block sensitive settings changes after an account takeover and give administrators an audit trail. Administrators can also temporarily turn off login challenges for ten minutes under Users > UserName > Security.

## Evidence and limitations

The feature supports only actions within Google products for users who use Google as their identity provider; SAML users are not supported. Temporary disabling should be used only after establishing credible contact with the user, and the description reflects the rollout at that time.

[Source](https://workspaceupdates.googleblog.com/2022/08/stronger-protection-for-sensitive-account-actions.html)
