# Google Cloud Directory Sync Now Follows Conflicting Account Management Settings

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-10

When Google Cloud Directory Sync (GCDS) encounters unmanaged accounts that conflict with accounts it is creating, it now follows the conflicting-account management settings configured in the Admin console. Depending on the administrator’s configuration, a user may be invited to transfer the account; if the request is not accepted, the administrator may replace the unmanaged account with a managed one, in which case the user receives a new @gmail.com address while retaining content in the unmanaged personal account.

## Practical use

This can reduce manual work when migrating users to business accounts and align directory-sync behavior with the organization’s existing policy.

## Evidence and limitations

The actual outcome depends on the administrator’s Admin console settings. The blog gives no migration success rate, duration, or compatibility information for all account types. The feature is available to all Google Workspace customers.

[Source](https://workspaceupdates.googleblog.com/2024/09/google-cloud-directory-sync-complies-with-conflicting-account-mgmt-settings.html)
