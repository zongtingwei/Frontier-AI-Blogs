# Google Calendar Supports Direct Birthday Events

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-19

Google Calendar now lets users create and modify birthday events directly on Android, addressing the previous limitation that birthdays were imported from Google Contacts but could not be created in Calendar. In the Calendar API, developers can use the eventType “birthday,” and Events.list and Events.watch support the birthday event filter. Birthday events support only a subset of event properties, while web and iOS support were planned for the future.

## Practical use

Useful for maintaining birthday reminders directly in Calendar and for developers who need to identify, list, or watch birthday events in integrations.

## Evidence and limitations

Birthday events do not support every event property, so API clients must avoid unsupported fields. The post describes initial mobile availability on Android; web and iOS support was not yet available at that time.

[Source](https://workspaceupdates.googleblog.com/2024/09/create-birthdays-in-google-calendar.html)
