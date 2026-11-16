# Google shared calendars let event editors see sharing members

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-04

The blog explained that users with “Make changes to events” permission could previously create events on shared calendars without knowing who those events were shared with; the update let them view calendar members to identify the audience. For users with writer permission, the Calendar API methods Acl.list and Acl.get could also return members, while Acl.watch could notify them of membership changes. Gradual rollout to Rapid and Scheduled Release domains was scheduled to start February 4, 2025, with visibility within 15 days.

## Practical use

Event editors can check the sharing audience when entering content, and developers can use the API to display members and track membership changes.

## Evidence and limitations

Viewing members does not grant permission to manage sharing: changing other users’ access still requires “Make changes and manage sharing” permission; the announcement covered all Workspace customers, Individual subscribers, and personal Google accounts.

[Source](https://workspaceupdates.googleblog.com/2025/02/know-who-event-is-shared-with-when-using-shared-google-calendars.html)
