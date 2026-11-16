# Google Apps Password Sync 1.4 fixes a crash

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2015.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2015-06-17

The blog announces Google Apps Password Sync 1.4, which fixes a silent crash after GAPS failed to retrieve an account’s email address attribute from Active Directory. The issue had only been observed on Windows Server 2003 at the time, but the official recommendation was to upgrade regardless of the Windows Server version.

## Practical use

Useful for administrators synchronizing accounts between GAPS and Active Directory, reducing silent exits caused by an attribute retrieval failure.

## Evidence and limitations

The blog only says the issue had been observed on Windows Server 2003; it gives no further information about other versions or additional fixes.

[Source](https://workspaceupdates.googleblog.com/2015/06/updated-version-of-google-apps-password.html)
