# Selected Google Meet hardware audit logs move to Application Setting events

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-29

The blog announced that audit logs for Google Meet hardware release channel, display power saving, home screen, phone calling, and alert recipient settings would move from the legacy Chromebox device-setting-change event to Change, Create, or Delete Application Setting events. The transition would begin on August 7, 2025, with events recorded in both locations temporarily; from August 28, these logs would no longer appear under the legacy event.

## Practical use

Provides event names and transition dates for administrators updating audit queries, event filters, and monitoring rules, including handling duplicate records during the transition.

## Evidence and limitations

The scope covered only the five listed settings and applied to all Google Workspace customers with Meet hardware devices. Changes were automatic and required no end-user action. The source did not explain migration of other settings’ logs or historical logs.

[Source](https://workspaceupdates.googleblog.com/2025/07/audit-log-changes-for-select-google.html)
