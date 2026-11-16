# Self-Diagnose ICS-Related Issues with Improved Google Calendar Audit Logs

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-05-22

The blog describes new fields added to Google Calendar audit logs for changes originating from third-party systems (such as Microsoft Exchange or IBM Notes), including the email sender's address, a message ID usable in Gmail audit logs, the sending system (e.g., Microsoft Exchange Server 2013), and the recipient. Admins can filter by Gmail ICS Parser in the API Kind field to see all third-party-originated changes.

## Practical use

Admins can independently investigate calendar changes from third-party systems in Admin console Reports > Calendar without relying on G Suite Support.

## Evidence and limitations

The feature is admins-only and applies to calendar changes sent via email with ICS attachments from third-party systems.

[Source](https://workspaceupdates.googleblog.com/2018/05/self-diagnose-ics-related-issues-with.html)
