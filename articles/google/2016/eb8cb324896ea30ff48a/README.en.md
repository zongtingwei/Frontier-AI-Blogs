# GADS 4.3.0 syncs additional LDAP attributes into Custom User Fields

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-06-16

The blog announces Google Apps Directory Sync (GADS) 4.3.0, which could sync additional LDAP attributes into Custom User Fields for SAML SSO or richer user profiles. An example is syncing an account ID from LDAP into a custom field for use in a SAML application; the release also fixed group permissions, City-field, and newline-containing group-description issues. Version 4.3.0 was later rolled back because of a bug, and version 4.3.2 was provided as the fix.

## Practical use

Administrators could populate custom fields from LDAP for SSO configuration while receiving the listed synchronization fixes.

## Evidence and limitations

The blog says version 4.3.0 was rolled back after launch; administrators should use version 4.3.2 from the download page. The feature requires the documented administrative setup.

[Source](https://workspaceupdates.googleblog.com/2016/06/google-apps-directory-sync-v430-sync.html)
