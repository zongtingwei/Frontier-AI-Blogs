# Deprecated Google Apps Admin APIs to Be Discontinued

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2015.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2015-03-23

Google announced that deprecated Google Apps Admin APIs would be discontinued on April 20, 2015, after which calls and application features depending on them would stop working. The post recommended moving authorization to OAuth2 and noted that ClientLogin, AuthSub, and OpenID 2.0 were also scheduled to shut down on that date. Gmail API became the replacement for Email Migration API v1 and v2, while v2 was scheduled for shutdown on November 1, 2015.

## Practical use

Developers could inventory affected domain-management, Drive, Calendar, and email-migration integrations and plan API and authorization migrations.

## Evidence and limitations

The source does not provide a complete discontinued-to-replacement API table. Dates and migration paths reflected the official plan at that time and required consultation of the migration guide.

[Source](https://workspaceupdates.googleblog.com/2015/03/final-reminder-deprecated-google-apps.html)
