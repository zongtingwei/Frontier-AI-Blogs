# View Supporting Calendar Delegates in Meeting Guest List

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-23

The blog announces that Google Calendar on the web now shows a new icon next to leaders who have a calendar delegate assisting with scheduling; hovering over the icon displays the person's information and allows initiating a chat directly. The icon appears in event details view, full-screen creation, and side-by-side scheduling view. It is independent of calendar sharing permissions and sourced via PeopleAPI relations "Assistant", "Admin Assistant", or "Exec Assistant", matching Google Contacts data; multiple assistants result in multiple icons.

## Practical use

Helps users quickly identify and contact the right scheduling support for a leader to streamline communication and event coordination; admins can refer to the documentation on maintaining these relationships via the Workspace Admin SDK API.

## Evidence and limitations

No admin control or end-user setting for this feature; icon data depends on PeopleAPI relationship data and will not appear if those relationships are not maintained; not based on calendar sharing permissions.

[Source](https://workspaceupdates.googleblog.com/2026/07/view-supporting-calendar-delegates-in-meeting-guest-list.html)
