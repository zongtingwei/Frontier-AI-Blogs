# Simplified Ways for Workspace Users to Add 2-Step Verification Methods

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-05-06

The blog describes a simplified 2-Step Verification (2SV) setup process: users can add Google Authenticator or hardware security keys before turning on 2SV. Hardware keys can register a FIDO1 credential or create a FIDO2 passkey requiring a local PIN; when users turn off 2SV in their account settings, enrolled second steps are no longer removed automatically, while administrator actions through the Admin console or Admin SDK still remove them.

## Practical use

Admins can use this information to plan 2SV enforcement and offboarding, while users can configure authenticators or security keys before activation.

## Evidence and limitations

This is a product description from the 2024 blog. User-initiated and administrator-initiated 2SV shutdowns have different effects. When the policy allowing passkeys to skip passwords is off, users still need their password with a passkey.

[Source](https://workspaceupdates.googleblog.com/2024/05/updates-for-configuring-two-step-verification-for-your-google-account.html)
