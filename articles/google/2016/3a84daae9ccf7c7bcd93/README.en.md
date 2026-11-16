# Update: Increased Account Security via OAuth 2.0 Token Revocation

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-09-21

The blog updated a previously announced and then deferred security policy: OAuth 2.0 tokens would be revoked when a user's password was changed, initially limited to mail scopes only, excluding Apps Script tokens, with Google Apps Marketplace apps also not subject to revocation. The change was scheduled to take effect October 5, 2016; afterward, third-party mail apps like Apple Mail and Thunderbird, multi-scope apps including a mail scope, and mobile mail apps would stop syncing after a password reset until re-authorized. Google noted password changes alone should not be relied on for account security.

## Practical use

Admins can prepare by notifying users of third-party mail apps that re-authorization is needed after password resets, and use the official account-security checklist for suspected compromises.

## Evidence and limitations

Initially limited to mail scopes; behavior for third-party mobile mail apps aligned with existing Gmail iOS/Android app requirements; additional scopes would be communicated in advance; not a complete account-security solution.

[Source](https://workspaceupdates.googleblog.com/2016/09/update-increased-account-security-via.html)
