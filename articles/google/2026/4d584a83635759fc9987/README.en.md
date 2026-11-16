# Calendar API adds secondary calendar ownership transfers and organization filtering

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-18

The blog introduced two Calendar API enhancements: administrators could transfer specific secondary calendars between users in the same organization without sending emails or requiring recipient confirmation, while an organization filter could be combined with user lists and the dataOwner field to inventory ownership ahead of changes tying secondary calendar lifecycles to their owners. Both features were announced for all Workspace customers, with gradual rollouts scheduled to begin June 18, 2026, for the transfer API and July 6 for the organization filter, each taking up to 15 days to become visible.

## Practical use

Administrators can use these capabilities to script secondary calendar inventories and targeted transfers, checking ownership and arranging reassignment before deleting users.

## Evidence and limitations

Transfers are limited to secondary calendars within the same organization; the source does not describe support for cross-organization transfers or primary calendars, and the organization filter and transfer API had different rollout dates.

[Source](https://workspaceupdates.googleblog.com/2026/06/secondary-calendar-management-API.html)
