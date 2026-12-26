# Email meeting guests from Google Calendar with the full capabilities of Gmail

Source: https://workspaceupdates.googleblog.com/2026/11/email-meeting-guests-from-google-Calendar-with-the-full-capabilities-of-Gmail.html

**Update (Dec 3, 2026):** We updated this post due to a changed in the planned rollout timing to Scheduled Release domains. That rollout will now start on January 5, 2027. We previously stated it would start on December 18, 2026.

To make it easier to send well-formatted meeting updates, share agendas, and verify Google Drive file access before sending, we’re updating the **Email guests** flow in Google Calendar on the web to open a native Gmail compose window directly from Calendar.

This provides the feature set of Gmail, including the ability to:

- **Customize recipients by RSVP status and swap in calendar delegates:** In the updated “Email guests” dialog in Calendar, you can choose which attendee groups to include (Yes, No, Maybe, Awaiting response, and Send copy to me) and preview or copy the recipient list. Building on our recent launch that [surfaces supporting calendar delegates in the meeting guest list](http://workspaceupdates.googleblog.com/2026/07/view-supporting-calendar-delegates-in-meeting-guest-list.html), if invited leaders have a designated assistant configured in Google Contacts or the Google Workspace Directory, you can check **Email calendar delegates instead** to automatically replace those leaders with their delegates in a single click.
- **Use pre-populated Gmail draft with event details:** Clicking **Compose in Gmail** opens a native Gmail compose window pre-filled with your selected recipients, the event title as the subject line, and an overview of the event in the email body.
- **Utilize full Gmail tools:** Structure agendas and follow-ups using rich text formatting (bold, bulleted lists, tables, inline images, hyperlinks, emojis, and @-mentions), draft or polish notes with “Help me write” (for eligible users), and use email signatures, Smart Compose, attachments, Confidential mode, and Schedule send.

Previously, clicking **Email guests** on a Calendar event on the web opened a basic plain-text dialog with a 2,400-character limit and no text formatting, automated Google Drive permission checks, email signatures, or AI writing tools.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEimxATDOUQXV3AuQiVUgTg7Iv9OIELu116ZFSFkU6S5uQHLPoPuk4XpZMhTQoFHHXQq8cPrjVlLX7o1x9zyGap3_dZSIRhqil54LPswFHZrLzV0PekQSFOMU21TYc8hfFxqvyizd1q6KB_hG_5qx1jfYGTfjtzOb6wuTvZoVgrJTlL8qfC199sDp_2iQK0/s1600/Email%20meeting%20guests%20from%20Google%20Calendar%20with%20the%20full%20capabilities%20of%20Gmail%20-%207054.png) | 
| *Select recipient groups by RSVP status or check “Email calendar delegates instead” in Google Calendar on the web, then click “Compose in Gmail” to open a native Gmail Compose window* | 

### Getting started

- **Admins:** There is no admin control for this feature. To enable the **Email calendar delegates instead** option for leaders in your organization, admins can configure user relationship fields (Assistant, Admin Assistant, or Exec Assistant) in the [Google Workspace Directory](https://developers.google.com/workspace/admin/directory/v1/guides/manage-users#user-relationships).
- **End users:** This feature will be **ON by default** in Google Calendar on the web ([calendar.google.com](http://calendar.google.com)). To email guests, click an event on your calendar, select the **Email guests** (envelope) icon, choose your recipient options, and click **Compose in Gmail**. Visit the Help Center to learn more about [emailing or chatting with invited guests](https://support.google.com/calendar/answer/37161?hl=en&co=GENIE.Platform%3DDesktop#zippy=%2Cemail-or-chat-with-invited-guests).

### Rollout pace

- [Rapid Release domains:](https://support.google.com/a/answer/172177) Extended rollout (Potentially longer than 15 days for feature visibility) starting on November 19, 2026, with expected completion by December 11, 2026
- [Scheduled Release domains:](https://support.google.com/a/answer/172177) Full rollout (1–3 days for feature visibility) starting on January 5, 2027

### Availability

- Available to all Google Workspace customers, Workspace Individual subscribers, and users with personal Google accounts.

### Resources

- Google Help: [Create an event - Email or chat with invited guests](https://support.google.com/calendar/answer/37161?hl=en&co=GENIE.Platform%3DDesktop#zippy=%2Cemail-or-chat-with-invited-guests)
- Google Workspace Updates Blog: [View supporting calendar delegates in meeting guest list](http://workspaceupdates.googleblog.com/2026/07/view-supporting-calendar-delegates-in-meeting-guest-list.html)
- Google Workspace Admin SDK Directory API: [Manage Users - User relationships](https://developers.google.com/workspace/admin/directory/v1/guides/manage-users#user-relationships)
