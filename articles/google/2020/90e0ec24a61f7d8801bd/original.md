# New events in Google Chat audit logs

Source: https://workspaceupdates.googleblog.com/2020/10/new-events-in-google-chat-audit-logs.html

### Quick launch summary

We’ve added audit logging for several new user events in Google Chat. Detailed audit logging is a critical component in effectively managing secure chat usage within your domain.

The new events include:

- Invite sent
- Message edited
- Attachment uploaded
- Attachment downloaded
- Room member added
- Room member removed

We’ve also expanded the information included with each audit log. The following additional fields are now populated for all events if they are available for that event:

- Message ID
- Room ID
- Room name
- Attachment name
- Attachment hash
- External room
- Room history setting
- Recipient
- Attachment URL

Note that these additional fields are only available via the [Reports API](https://developers.google.com/admin-sdk/reports/v1/get-start/getting-started) or [security investigation tool](https://support.google.com/a/answer/7575955).

### Getting started

- **Admins**: This feature will be available by default in the Admin console. Visit the Help Center to learn more about [using and customizing audit logs with Chat.](https://support.google.com/a/answer/9142478)
- **End users:** There is no end user setting for this feature.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on October 27, 2020

### Availability

- Available to Workspace Business Starter, Business Standard, Business Plus, Enterprise Standard, and Enterprise Plus, as well as G Suite Basic, Business, Education, Enterprise for Education, and Nonprofits customers
- Not available to Workspace Essentials and Enterprise Essentials customers
