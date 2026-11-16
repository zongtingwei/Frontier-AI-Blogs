# Assign calendars to Google Meet hardware in bulk using CSV

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-09

The blog introduced CSV uploads for assigning or unassigning calendars to Google Meet hardware in bulk, reducing per-device operations; leaving the assignedCalendarResourceEmail cell empty removed an assignment. Personal calendars could be assigned to multiple devices, but a room calendar resource could be assigned to only one device at a time, requiring one upload to unassign it and a second to assign it elsewhere; administrators needed the “Manage calendar assignment” privilege.

## Practical use

Provides operational guidance for configuring or migrating calendars across large device fleets, including how to remove assignments and sequence room-resource transfers.

## Evidence and limitations

Without the required privilege, calendar updates would fail while other changes, such as settings or organizational unit updates, could still apply, so an upload should not be treated as an all-or-nothing operation. The announcement covered all Workspace customers, with a gradual rollout scheduled from March 9, 2026, taking up to 15 days; time savings were not quantified.

[Source](https://workspaceupdates.googleblog.com/2026/03/assign-google-calendars-to-google-meet.html)
