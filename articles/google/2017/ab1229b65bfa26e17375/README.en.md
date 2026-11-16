# Calendar Email Notification Logs in Admin Console

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-05-30

The blog announces calendar email notification logs in the Calendar audit section of the Admin Console. Calendar actions such as invitations, updates, RSVPs, and sharing generate email notifications, which can be inadvertently triggered by third-party calendar clients or go missing due to Gmail filters or accidental deletions. Each log entry shows the notification type, sender, recipient, and the calendar client that triggered it, plus a Message-ID that can be cross-referenced with Email Audit logs to confirm delivery.

## Practical use

Helpdesk admins can use these logs to troubleshoot missing or inadvertently triggered calendar notifications and verify delivery via Message-ID against email audit logs.

## Evidence and limitations

A 2017 admin-focused feature announcement; field details follow the Help Center documentation of that time.

[Source](https://workspaceupdates.googleblog.com/2017/05/calendar-email-notification-logs-in.html)
