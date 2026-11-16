# New version of Google Apps Directory Sync tool available

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2011.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2011-11-15

The blog announced a new version of the Google Apps Directory Sync tool with improvements including: synchronizing only passwords changed since the previous sync, an option to prevent a sync from suspending/deleting admin accounts not found in the LDAP server, improved sync simulation UI performance, support for Base64-encoded passwords, logs encoded in UTF-8 by default for non-ISO characters, a logging level menu ordered by decreasing verbosity, and logging for suspended accounts not deleted due to the current configuration.

## Practical use

Administrators configuring LDAP sync can use the incremental password sync, admin account protection, and logging improvements to reduce accidental account deletion and improve sync efficiency.

## Evidence and limitations

Information is from a 2011 tool version announcement; feature state should be checked against the release notes of that time. Covers Google Apps, Business, Government and Education editions.

[Source](https://workspaceupdates.googleblog.com/2011/11/new-version-of-google-apps-directory.html)
