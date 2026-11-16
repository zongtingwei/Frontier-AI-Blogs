# Know who an event is shared with when using shared Google Calendars

Source: https://workspaceupdates.googleblog.com/2025/02/know-who-event-is-shared-with-when-using-shared-google-calendars.html

### What’s changing

Users can have one of the following access permissions for [shared Google Calendars](https://support.google.com/calendar/answer/37082?hl=en&authuser=1):

- “See only free/busy (hide details)”
- “See all event details”
- “Make changes to events”
- “Make changes and manage sharing”

The “Make changes to events” permission enables users to create events on shared calendars, but when those events are created, the user does not know which other users the event is shared with.

To improve upon experience and ensure users are aware of who they are sharing content with, users with the ability to “Make changes to events” can now see the members of the shared calendar, i.e. who their events are shared with.

![users with the ability to “Make changes to events” can now see the members of the shared calendar, i.e. who their events are shared with.](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiGz64oMrvIor9db2fhDyKuZGgGdOnvNYIi9ZRQjQAPFfNS32g7lAX8Rql2xG3BjCz7rRCBCxGhbXvvCaUAvvpt-kfqXZqkAy33wQRxqT6fWvxuNwWz0L2aDoGYDAHHdoRVZNkGzP4zcLB5wbLHwl2VqXva8VHD5BNQgW0-Qb0vnMImKrr75ZhJizGaSK8/s16000/5iZznYA9jy6wwVU.png)

### Getting started

- **Admins:** As an admin, you can control how much calendar information people in your organization can share with users external to your organization. You can also set the default level of sharing for users within your organization. Visit the Help Center to learn more about [setting Calendar sharing options.](https://support.google.com/a/answer/60765?hl=en#zippy=%2Callow-or-restrict-external-sharing%2Cset-a-default-for-internal-sharing) 
- **End users:** On Calendars with “make changes to events” access permission, you will now see the members of calendars. You can control the access permission of other users for your Calendars only on Calendars with “make changes and manage sharing” access permissions. Visit the Help Center to learn more about [sharing your calendar with someone.](https://support.google.com/calendar/answer/37082?hl=en&authuser=1) 
- **Developers:** For Calendars where a user has “make changes to events” (aka “writer”) permissions, the [Acl.list](https://developers.google.com/calendar/api/v3/reference/acl/list) and [Acl.get](https://developers.google.com/calendar/api/v3/reference/acl) method will newly return the members of the shared calendar and [Acl.watch](https://developers.google.com/calendar/api/v3/reference/acl/watch) will notify about changes to members.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on February 4, 2025

### Availability

- Available to all Google Workspace customers, Workspace Individual Subscribers, and users with personal Google accounts
