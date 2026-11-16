# Read and Write Out of Office and Focus Time Events Using the Calendar API

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-11-17

The Google Calendar API expanded read and write support for Out of Office and Focus Time events, allowing developers to synchronize availability with external systems. Examples include creating Out of Office entries from vacation requests and blocking Focus Time for training. The API also supports selecting event types and setting features such as automatic meeting declines and do-not-disturb status; updated responses include full properties and the actual user as organizer.

## Practical use

Organizations can connect HR, training, workplace, and calendar systems while reducing duplicate manual entry.

## Evidence and limitations

Developers must use eventType to distinguish regular, Out of Office, Focus Time, and Working Location events and review assumptions based on previous response values. Out of Office and Focus Time support different Workspace editions, as listed in the blog.

[Source](https://workspaceupdates.googleblog.com/2023/11/calendar-api-read-write-out-of-office-and-focus-time-events.html)
