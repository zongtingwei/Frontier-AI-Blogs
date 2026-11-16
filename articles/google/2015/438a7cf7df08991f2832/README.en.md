# How Google Apps Vault admins set new retention rules

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2015.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2015-07-06

The blog describes two choices when creating a new Google Apps Vault retention rule: expunge only messages deleted by employees during the coverage period, or expunge messages even when they remain in users’ mailboxes. Existing rules were not affected. The second choice could remove messages employees expected to keep; with a 365-day default retention period and no custom rules or holds, Vault would delete every message in the domain older than one year.

## Practical use

It helps administrators define the deletion scope of new retention policies and assess the compliance and business-retention impact of applying a rule to all mailbox messages.

## Evidence and limitations

The description reflects Vault behavior documented in 2015. The example depends on having no custom rules or holds, so it does not establish deletion scope for other configurations.

[Source](https://workspaceupdates.googleblog.com/2015/07/changing-how-google-apps-admins-set-new.html)
