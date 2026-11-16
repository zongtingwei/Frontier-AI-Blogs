# Google Apps Directory Sync Updated with Performance and Sync Enhancements

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2011.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2011-06-30

A new Google Apps Directory Sync version added several improvements. The official report claimed that overall synchronization was 7x to 14x faster and introduced Suppressed Domain for User Profiles and support for multiple LDAP attributes for givenName and familyName. It also added request throttling for serverbusy errors during Profile and Contact sync, a suspend limit for UserSync, and an option to flush the cache from the config-manager interface.

## Practical use

Directory administrators could use these options to improve synchronization efficiency and manage LDAP mapping, server-busy retries, user suspension limits, and cache maintenance.

## Evidence and limitations

The 7x to 14x improvement was a self-reported overall range with no test environment, data scale, or baseline; the blog also gives no detailed compatibility information for the individual features.

[Source](https://workspaceupdates.googleblog.com/2011/06/updated-version-of-google-apps_30.html)
