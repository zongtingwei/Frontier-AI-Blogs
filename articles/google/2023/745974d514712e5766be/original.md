# Join client-side encrypted meetings from your mobile device

Source: https://workspaceupdates.googleblog.com/2023/08/mobile-support-client-side-encryption-meet.html

### What’s changing

Beginning today, you can join a client-side encrypted meeting directly from the Google Meet and [Calendar apps](https://workspaceupdates.googleblog.com/2023/07/client-side-encryption-for-google-calendar-on-mobile.html).

[Client-side encryption](https://workspaceupdates.googleblog.com/2022/08/client-side-encryption-for-google-meet.html)gives users direct control of their encryption keys and the identity service that authenticates those keys. Further, client-side encryption ensures that Google cannot access audio and video content under any circumstances. Our original announcement has more information about

[client-side encryption in Meet](https://workspaceupdates.googleblog.com/2022/08/client-side-encryption-for-google-meet.html).

### Getting started

- **Admins:** 
- Admins need to [configure how Meet connects to a key service and identity provider](https://support.google.com/a/answer/10743588) before turning on client-side encryption for users.
- Additionally, admins need to add a new client-side-encryption client for mobile devices in their IDP settings. [Learn more about configuring Client-side encryption here](https://support.google.com/a/answer/10745596?hl=en).
- **End users:** 
- Use our Help Center to learn more about [client-side encryption for Meet](https://support.google.com/meet/answer/11605714).
- **Organizing calls:** 
- In a [calendar event with Meet video conferencing](https://support.google.com/calendar/answer/12928168?hl=en&co=GENIE.Platform%3DAndroid), navigate to Settings (cog-wheel icon) > Security and select “Add encryption”.
- Note: All participants must be invited to the call, either via the Calendar event or within the meeting. 
- **Participating in calls:** 
- Client-side encrypted meetings will start once the meeting organizer arrives — there are no other restrictions or changes for meeting participants.

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on August 24, 2023

### Availability

- Available to Google Workspace Enterprise Plus, Education Standard, and Education Plus customers hosting client-side encrypted calls
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Education Fundamentals, The Teaching and Learning Upgrade, Frontline, and Nonprofits customers
