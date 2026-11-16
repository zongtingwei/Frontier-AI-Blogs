# Google Apps Password Sync (GAPS) Updated to v1.6

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-07-06

GAPS v1.6 added support for Windows Server Core 2008/2012 installations (requiring Service Account authentication for Core installs), command-line installation and configuration, LDAP configuration using the GAPS service security context (removing the need for AD administrator credentials), and crash reporting stored locally on the GAPS server, while dropping Windows Server 2003 support. Fixes include retrying network timeouts and 5xx errors when refreshing the OAuth access token, and preventing non-domain-admins from starting the configuration wizard.

## Practical use

Admins can determine whether to download the updated version and understand changes to Core Server installs, command-line deployment, and service account authentication.

## Evidence and limitations

Impacts admins only, with admin action required to download the latest version; describes the feature set of that version at the time.

[Source](https://workspaceupdates.googleblog.com/2016/07/updated-version-v16-of-google-apps.html)
