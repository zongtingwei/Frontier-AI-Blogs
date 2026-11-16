# Google Workspace incremental exports support scheduled organizational data backups

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-26

The blog introduced incremental exports of organizational data to an organization's own Google Cloud Storage bucket, with automated Gmail, Drive, and Chat exports scoped by organizational unit, group, or specific users. The approach combined quarterly, semiannual, or annual full baseline backups with more frequent incremental backups, such as exporting the previous five days of data every three days; Google said this could shorten completion times, reduce storage consumption and costs, and support more frequent backups.

## Practical use

The announcement provides concrete guidance for administrators designing backups with different scopes and schedules, avoiding repeated exports of the entire organization's data.

## Evidence and limitations

Availability at the time was listed for Enterprise Plus customers with Assured Controls and Assured Controls Plus; an extended rollout began on June 24, 2026, and could take longer than 15 days. Performance and cost benefits were vendor descriptions, without quantitative tests or recovery validation.

[Source](https://workspaceupdates.googleblog.com/2026/06/streamline-your-data-backups-with-incremental-exports-for-Google-Workspace.html)
