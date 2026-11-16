# SSO + network mask domains can now force Google password reset on next login

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-05-23

The blog announces an admin control update: customers using third-party identity providers (IdPs) via SAML previously could not enforce the 'Require password change' setting. At that time, SSO domains with a network mask defined could enable it via the Admin console or Admin SDK, forcing users to change their Google password at next login with G Suite or Cloud Identity credentials.

## Practical use

Admins can check applicability under Admin console > Security > Network masks; useful for generating a temporary password that users must change on next login when they sign in with G Suite credentials.

## Evidence and limitations

Only affects domains with both a SAML IdP configured for SSO and a network mask; SSO domains without a network mask keep the option OFF and cannot enable it. Available immediately for Rapid and Scheduled Release domains, all G Suite editions.

[Source](https://workspaceupdates.googleblog.com/2019/05/force-password-reset-3rd-party-identity.html)
