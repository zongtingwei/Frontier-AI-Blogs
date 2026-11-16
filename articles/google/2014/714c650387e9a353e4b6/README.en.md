# Calendar API v3 Default Quota Increased Tenfold

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2014.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2014-12-04

The official report says the default quota for Calendar API v3 was increased tenfold to 1 million requests per day, allowing an application to support ten times as many users without applying for more quota. Developers needing additional free quota could apply through the developer console, and the report recommends push notifications, incremental synchronization, larger page sizes, updating changed events, and exponential backoff.

## Practical use

Useful for scaling calendar integrations while reducing unnecessary polling and repeated full collection reads through push notifications and incremental synchronization.

## Evidence and limitations

The 1 million figure is the default daily quota stated in the report. Higher quota required an application, and actual capacity depended on approval and request patterns.

[Source](https://workspaceupdates.googleblog.com/2014/12/quota-for-calendar-api-v3-now-10-times.html)
