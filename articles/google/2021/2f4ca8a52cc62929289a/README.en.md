# Google Calendar API Query Quotas Change to Per-Minute Management

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-06-18

The blog states that Google Calendar API query usage changed from daily monitoring and limits to per-minute monitoring and limits. When a quota is exceeded, requests are rate-limited until quota becomes available instead of causing all remaining requests for the day to fail. The official guidance recommends push notifications, randomized request timing, incremental synchronization with sync tokens, larger page sizes, updating events only when they change, and exponential backoff for retries.

## Practical use

Developers can use this guidance to revise synchronization and retry strategies, reduce bursts that trigger throttling, and inspect usage and quotas in the Google API Console.

## Evidence and limitations

This is the blog’s description of quota behavior in 2021; it lists no numeric quota values. The recommendations are engineering guidance and do not guarantee a particular throughput for any application.

[Source](https://workspaceupdates.googleblog.com/2021/06/google-calendar-api-update.html)
