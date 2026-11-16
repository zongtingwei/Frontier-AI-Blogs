# Calendar API distinguishes events created from Gmail

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-05-30

Starting May 30, 2024, future-dated events created from Gmail use the eventType “fromGmail” in the Calendar API, show the email recipient as organizer, and support filtering in Events.list and Events.watch. Calendar clients may render them differently and link back to the original email.

## Practical use

Developers can identify email-imported events, revise filtering logic, and avoid restricted updates to fromGmail events. Currently, only reminders, colorId, visibility, status, and extendedProperties may be updated.

## Evidence and limitations

The post says rollout is gradual by domain; filtering for eventType “default” will no longer return events extracted from emails. No end-user action is required.

[Source](https://workspaceupdates.googleblog.com/2024/05/google-calendar-api-event-type-fromgmail.html)
