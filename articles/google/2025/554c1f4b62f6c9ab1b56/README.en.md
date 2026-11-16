# Google Meet Hardware Admin Logs Gain More Granular Information

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-01

The blog describes more granular Google Meet hardware Admin log events and replaces the “HANGOUTS DEVICE SETTING” category with “GOOGLE MEET HARDWARE.” Changes to device lifecycle state, organizational-unit membership, properties, bulk actions, and commands will be logged under the new event type, with fields such as device ID, serial-number resource IDs, device type, actions, and setting names.

## Practical use

Administrators can use the expanded audit trail to track Meet hardware changes, troubleshoot issues, and update log filters, scripts, or rules. The new event filter became visible in the interface on July 7, 2025, and administrators could use the transition period to update scripts or rules.

## Evidence and limitations

“Chromebox for meetings Device Setting Change” will move to “APPLICATION SETTING” in a later launch. After the new filter appears, data remains under “Hangouts Device Settings” temporarily and begins appearing under the new events on July 21, 2025. Some fields are hidden by default and require Manage columns.

[Source](https://workspaceupdates.googleblog.com/2025/07/google-meet-hardware-admin-log-event-improvements.html)
