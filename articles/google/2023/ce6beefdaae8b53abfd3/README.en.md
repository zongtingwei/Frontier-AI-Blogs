# Certain Google Meet hardware information will no longer be accessible on the Admin console

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-12-19

The blog describes changes to how certain Google Meet hardware information can be accessed: exports from the Meet Devices list page will no longer include the fields assignedCalendarGeneratedResourceName, assignedRoomResourceName, assignedRoomBuilding, and assignedRoomFloor, and hardware-issue email alerts will no longer include the "Asset location" value. The information remains available on the device detail page under the Calendar card, or via the resources.calendars.list method in the Admin SDK API using the resource calendar email. The change began gradual rollout on January 2, 2024, affects all Workspace customers with Meet hardware devices, and requires no end-user action.

## Practical use

Admins can anticipate changes to exports and alert emails, and switch to the device detail page or Admin SDK API to retrieve meeting-room location information without disrupting workflows.

## Evidence and limitations

API queries require the resource calendar email; details are governed by the official Help Center documentation.

[Source](https://workspaceupdates.googleblog.com/2023/12/certain-google-meet-hardware-information-no-longer-accessible-on-admin-console.html)
