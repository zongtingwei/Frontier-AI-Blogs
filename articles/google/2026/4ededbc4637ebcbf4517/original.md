# Secondary calendars will now follow the lifecycle of their owner

Source: https://workspaceupdates.googleblog.com/2026/10/secondary-calendars-will-now-follow-the-lifecycle-of-their-owner.html

As announced [earlier this year](https://workspaceupdates.googleblog.com/2026/03/an-update-on-secondary-calendar-lifecycle-changes-and-a-new-API.html), we are now rolling out the secondary calendar lifecycle changes for non-personal Workspace accounts: secondary calendars will now follow the lifecycle of their owner, meaning that when a user account is deleted, any secondary calendars owned by that user will be deleted as well. Similarly, when a user is [suspended](https://knowledge.workspace.google.com/admin/users/suspend-a-user-temporarily), their owned secondary calendars will be suspended as well. This matches the behavior of primary calendars. To preserve a secondary calendar, ownership must be transferred to a new user before the original owner's account is deleted or suspended.

This update strengthens organizational data governance by ensuring that every secondary calendar is tied to a valid owner that determines organizational settings and policies applying to the data.

### Getting started

- **Admins:** Admins can transfer secondary calendars [in the admin console](https://knowledge.workspace.google.com/admin/calendar/cancel-or-transfer-events-or-secondary-calendars-before-deleting-a-user) or [by using the Calendar API](https://developers.google.com/workspace/calendar/api/v3/reference/calendars/transferOwnership).
- **End users:** Users can transfer their secondary calendars in Calendar Settings. Visit the Help Center to [learn more](https://support.google.com/calendar/answer/78739).

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Extended rollout (potentially longer than 15 days for feature visibility) starting on October 5, 2026

### Availability

- Available to all Google Workspace customers and Workspace Individual subscribers

### Resources

- Google Workspace Admin Help: [Cancel or transfer events or secondary calendars before deleting a user](https://knowledge.workspace.google.com/admin/calendar/cancel-or-transfer-events-or-secondary-calendars-before-deleting-a-user) 
- Google Help: [Transfer calendars or events in Google Calendar](https://support.google.com/calendar/answer/78739)
- Google Workspace Updates Blog: [An update on secondary calendar lifecycle changes and a new API](https://workspaceupdates.googleblog.com/2026/03/an-update-on-secondary-calendar-lifecycle-changes-and-a-new-API.html) 
- Google Workspace Updates Blog: [Improving secondary calendar management with dedicated owners](https://workspaceupdates.googleblog.com/2025/11/secondary-calendar-management-with-dedicated-owners.html)
