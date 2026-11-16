# Changes to Manage Google Meet hardware and calendars privilege

Source: https://workspaceupdates.googleblog.com/2025/09/changes-meet-hardware-calendar-admin-privilege.html

### What’s changing

To improve security and clarity, the Manage Google Meet hardware and calendars privilege will no longer grant broad access to all calendars in your organization.

- **Currently:** This privilege allows admins to assign calendars to Meet hardware devices AND grants full read/write access to all calendars in your organization.
- **Starting October 15, 2025:** This privilege will no longer grant read/write access to your organization’s Google Calendars. You’ll still be able to use the privilege to manage Google Meet hardware devices and assign calendars to them.

### Who’s impacted

- Admins with the Manage Google Meet hardware and calendars privilege

### Why it’s important

This update lets you grant calendar access independently of Google Meet hardware privileges. It ensures that administrators who only manage Meet hardware can no longer access sensitive calendar data across the organization, minimizing security risks.

### Getting started

- **Admins:** With this change, there are two potential actions for admins:
- **Option 1: Do nothing.** If your Meet hardware admins do not need access to all of your organization’s Google Calendars, no action is required. On October 15, 2025, delegated admins will no longer be able to access user calendars using the “Manage Google Meet hardware and calendars” privilege. They will retain the ability to assign calendars to devices via the Meet hardware Admin console.
- **Option 2: Grant the ‘Manage Calendars’ privilege to Admins.** If your admins need the same level of calendar control as they had before, you must grant them the Calendar application’s “Manage Calendars” privilege before October 15, 2025. This will give them full read/write access to all Google Calendars in your organization.
- **End users:** No end user impact

### Rollout pace

- **Available Now:** You can assign the new "Manage Calendars" privilege to relevant admins.
- **Starting October 15, 2025:** The "Manage Google Meet hardware and calendars" privilege will be automatically restricted, removing broad calendar access.

### Availability

- Available to all Google Workspace customers with Google Meet hardware devices
