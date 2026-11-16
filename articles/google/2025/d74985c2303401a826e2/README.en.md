# Google Workspace expands Exchange Online email and calendar migration

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-10

The blog announced general availability of the data migration service for moving email from Microsoft Exchange Online to Gmail through the Admin console, including delta migrations that bring over new emails without duplicating previously migrated content. It also introduced an open beta for migrating users' calendars and events to Google Calendar, either separately or alongside email, and increased the number of users that could be migrated at a time to 250.

## Practical use

This supports planning phased migrations from Exchange Online to Workspace and using delta migrations to capture emails received after the initial migration.

## Evidence and limitations

Email migration was generally available at the time, while calendar migration remained in open beta, so they should not be treated as equally mature. The source required Workspace super admin and Microsoft Teams Entra Administrator roles and limited availability to the listed Workspace editions; it provided no measured migration speed, success rate, or data-integrity results.

[Source](https://workspaceupdates.googleblog.com/2025/06/migrate-email-calendar-content-from-microsoft-exchange-online-to-google-workspace.html)
