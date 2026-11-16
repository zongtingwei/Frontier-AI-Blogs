# Certain Google Meet hardware information will no longer be accessible on the Admin console

Source: https://workspaceupdates.googleblog.com/2023/12/certain-google-meet-hardware-information-no-longer-accessible-on-admin-console.html

### What’s changing

We’re making some changes to how certain Google Meet hardware information can be accessed:

- The following fields will no longer be [exported from](https://support.google.com/a/answer/4489450?hl=en#zippy=%2Cdownload-a-list-of-devices) the Meet Devices list page of the Admin console *(Devices > Google Meet hardware > Devices):* 
- assignedCalendarGeneratedResourceName
- assignedRoomResourceName
- assignedRoomBuilding
- assignedRoomFloor
- If you receive [email alerts](https://support.google.com/a/answer/9269992) when a hardware issue is detected, those emails will no longer include the “Asset location” value.

This information can still be found by going to the device detail page under the Calendar card or by querying the

[resources.calendars.list](https://developers.google.com/admin-sdk/directory/reference/rest/v1/resources.calendars/list)method in the Admin SDK API using the resource calendar email.

### Getting started

- **Admins:** Visit the Help Center to learn more about [connectivity and peripheral alerts](https://support.google.com/a/answer/9269992).
- **End users:** There is no end user impact or action required.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on January 2, 2024

### Availability

- This update impacts all Google Workspace customers with Meet Hardware devices.
