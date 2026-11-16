# Google Meet eCDN Reduces Live-Stream Bandwidth Consumption

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-07-23

The blog introduces Enterprise Content Delivery Network (eCDN) support for Google Meet ultra-low-latency live streams. When enabled by administrators, media can be automatically shared among nearby peers, reducing repeated retrieval from Google servers; the blog says bandwidth consumption has the potential to fall to a fraction of the traffic volume. eCDN is off by default, can be configured by group and finer network scopes, and can be monitored with the Meet Quality Tool.

## Practical use

It is intended for large internal town halls, weekly broadcasts, and similar events to reduce gateway strain while preserving low-latency viewing.

## Evidence and limitations

The fraction-of-traffic statement is a potential benefit, not a guaranteed measured ratio. The feature applies only to customers who have received the ultra-low-latency live-streaming experience and requires administrator enablement.

[Source](https://workspaceupdates.googleblog.com/2024/06/reduce-live-stream-bandwidth-consumption-with-ecdn-for-google-meet.html)
