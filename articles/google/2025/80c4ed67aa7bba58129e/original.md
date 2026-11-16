# Now generally available: improved syncing experience between Google Calendar and third-party calendars

Source: https://workspaceupdates.googleblog.com/2025/02/improved-syncing-experience-between-google-calendar-and-3p-calendars-now-generally-available.html

### What’s changing

In June of 2024, we [introduced](https://workspaceupdates.googleblog.com/2024/06/improved-syncing-experience-between-google-calendar-and-3p-calendars.html) an improved email notification experience between Google Calendar and third-party calendar services, like Outlook, via beta. Beginning today, this update is now generally available.

Specifically, this update addresses feedback we’ve heard from our customers regarding the syncing experience from Google Calendar to third-party calendars. Event guests will now enjoy a more reliable syncing experience and less calendar emails in their inbox.

- Google Calendar will send additional filterable emails to improve event sync accuracy when users make updates to recurring events.
- Email notifications purely intended to sync information will be easily filterable by the recipients. They will display a banner in the email body with instructions on how to create inbox filters to hide similar emails, which can help to minimize clutter in recipients’ inbox.
- At scale, Outlook system administrators can use Microsoft’s Powershell to implement an email filter rule for these messages for all users.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj9FscJMC5qKVG7l9JmXX8x-W9R8ZgOMpB_lEFcOIMSYSNmJknjP3RIm7PtvTvZOY5HHnlEyh8KZCDKsjbG_X5gm8EE1J2aK0k-PyQqu8058yJ5QUGhxcIZoR6qOoEJX7qhWbaacDvG_WtoIsffhtdGOteOmMhW1Gk6PdsiSHXQWEImRpR-RgTzgBRod9M/s16000/image%20(13).png>)

### Additional details

With this release, we have also updated a user invisible email header, Envelope-Sender address (also called Return-Path or bounce) to improve reliability of DMARC alignment when delivering to third-party recipients.

### Getting started

- **Admins:** Visit the Help Center to learn more about how to [filter Google Calendar email notifications](https://support.google.com/a/answer/14957193).
- **End users:** Visit the Help Center to learn more about [managing Google Calendar invites in other calendar services](https://support.google.com/calendar?p=filter_invitations).

### Rollout pace

- [Rapid Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on February 3, 2024
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on March 4, 2025

### Availability

- Available for all Google Workspace customers
