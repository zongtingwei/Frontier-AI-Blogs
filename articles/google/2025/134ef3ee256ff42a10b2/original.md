# New Chat Usage Analytics Updates for Admins and Developers

Source: https://workspaceupdates.googleblog.com/2025/02/chat-usage-analytics-updates.html

### What’s changing

In December 2024, we introduced [new, detailed usage reports for Google Chat](https://workspaceupdates.googleblog.com/2024/12/google-chat-usage-reports.html). These reports help admins better understand how their teams are using Chat, allowing them to analyze engagement, drive adoption, configure safety features, and more. These reports aggregate data at the group and organization level, to provide relevant insights for Workspace admins while protecting individual privacy.

Starting today, [customerUsageReports.get](https://developers.google.com/admin-sdk/reports/v1/appendix/usage/customer/chat) and [userUsageReports.get](https://developers.google.com/admin-sdk/reports/v1/appendix/usage/user/chat) for Google Chat are available via the Admin SDK Reports API for customers to use in their own customized dashboards and reporting tools. This gives admins more ways to analyze Chat usage data.

Please refer to the table below to learn about the metrics available to you:

*Most metrics are available for periods of 1, 7, and 28 days.*

*\*Available for 28 days only*

### Additional details

We’ve also added four new fields and one additional event available in Chat Audit Logs and surfaced in the Security Investigation Tool. In addition to providing even more context on Chat usage, admins can leverage these additional data points in their own custom reporting.

The fields are:

**Conversation ownership indicates whether the conversation, where a specific Chat event occurs, is owned by the organization or by an external entity. These possible values include:**

- Internally owned: conversation is owned by the admin’s organization
- Externally owned: conversation is owned by an external entity

**Conversation type indicates the type of conversation where the event occurs:**

- User-to-user direct message
- User-to-app direct message
- Group chat
- Space

**Message type indicates type of the message in Message sent and Message edited events:**

- Regular message
- Voice message
- Video message
- Huddle

**Attachment status indicates whether the message was sent with an attachment (image or file):**

- Has attachment
- No attachment

Additionally, we’ve added a new event, “Conversation Read”. Every time a user opens a conversation and reads one or more unread messages, an event will be logged.

### Getting started

- **Admins:** Visit the Help Center to learn more about [understanding Chat usage with analytics](https://support.google.com/a/answer/15560233), [viewing Apps reports for your organization](https://support.google.com/a/answer/6072773) and [using the security investigation tool](https://support.google.com/a/answer/7575955).
- **Developers:** Check out our developer documentation for more information on [Chat Audit Activity Events](https://developers.google.com/admin-sdk/reports/v1/appendix/activity/chat). and [CustomerUsageReports.get](https://developers.google.com/admin-sdk/reports/v1/appendix/usage/customer/chat) and [UserUsageReport.get](https://developers.google.com/admin-sdk/reports/v1/appendix/usage/user/chat).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Available now.

### Availability

- **New Chat usage metrics in Report API** are available for all Google Workspace customers.
- **The security investigation tool** is available for Google Workspace

- **Enterprise** Standard and Plus
- **Education** Standard and Plus
- **Enterprise** Essentials Plus
- **Frontline** Standard
- And **Cloud Identity Premium** customers

### Resources

- [Developer documentation: Reports API Overview](https://developers.google.com/admin-sdk/reports/v1/get-start/overview)
- [Developer Documentation: Google Chat Parameters: CustomerUsageReports.get](https://developers.google.com/admin-sdk/reports/v1/appendix/usage/customer/chat)
- [Developer Documentation: Google Chat PArameters:  UserUsageReport.get](https://developers.google.com/admin-sdk/reports/v1/appendix/usage/user/chat)
- [Developer Documentation: Chat Audit Activity Events](https://developers.google.com/admin-sdk/reports/v1/appendix/activity/chat)
- [Developer Documentation: Admin SDK API developer platform release notes](https://developers.devsite.corp.google.com/admin-sdk/docs/release-notes)
- [Google Workspace Admin Help: Understand Chat usage with analytics](https://support.google.com/a/answer/15560233)
- [Google Workspace Admin Help: View Apps reports for your organization](https://support.google.com/a/answer/6072773)
- [Google Workspace Admin Help: About the security investigation tool](https://support.google.com/a/answer/7575955)
- [Workspace Updates Blog: New Google Chat usage reports provide deeper insights into user engagement](https://workspaceupdates.googleblog.com/2024/12/google-chat-usage-reports.html)
