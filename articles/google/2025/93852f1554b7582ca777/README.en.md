# Google Meet Hardware Management Is Separated from Organization-Wide Calendar Access

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-17

The blog announced that, starting October 15, 2025, the Manage Google Meet hardware and calendars privilege would no longer include read/write access to every calendar in an organization, while retaining hardware management and calendar assignment capabilities. Hardware-only administrators needed no action; administrators requiring the previous level of calendar control had to receive the Calendar application's separate Manage Calendars privilege before that date, separating authorization for hardware management from calendar access.

## Practical use

Useful for reviewing administrator roles and migrating permissions by identifying which hardware administrators actually need organization-wide calendar access.

## Evidence and limitations

The change applies to Workspace customers with Google Meet hardware and has no end-user impact. Granting Manage Calendars separately still provides full read/write access to all organizational calendars, rather than fine-grained calendar permissions.

[Source](https://workspaceupdates.googleblog.com/2025/09/changes-meet-hardware-calendar-admin-privilege.html)
