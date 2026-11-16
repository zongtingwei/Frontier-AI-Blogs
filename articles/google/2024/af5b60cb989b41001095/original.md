# External participants can now join Google Meet client-side encrypted calls

Source: https://workspaceupdates.googleblog.com/2024/04/external-participants-client-side-encrypted-google-meet-calls.html

### What’s changing

We’re enhancing the experience for client-side encrypted Google Meet calls to include support for inviting external participants, including users without a Google account. Admins will need to turn on access for external participants and determine which identity provider the guest uses to join.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjlA670O5CukLoRKKpfC9s8vCXgyHVPM0LXCxyK9tTkU58W0tNioIN-64Z3_fUVtT3X44O_0gjNbya74s4-twI4bwnV2qbWls9KeSm1heyVotjBbQcJCvhlLWHx9hQc6ljmv20jtIPZHPXxMux1kiJELOcnAxL_Lx9nao0AcBXGjlw8fdwQaSU-AlqKucg/w640-h558/cse.png)

### Who’s impacted

Admins and end users

### Why it’s important

Meet already encrypts all of your data [at rest](https://cloud.google.com/security/encryption-at-rest/default-encryption) and [in transit](https://cloud.google.com/security/encryption-in-transit) between our facilities — client-side encryption gives users direct control of their encryption keys and the identity service that they choose to authenticate for those keys. Adding support for external participants means customers can collaborate with any of their stakeholders safe in the knowledge that only the meeting participants can decrypt the call media. This feature further extends the privacy and compliance capabilities of Google Meet and is the latest security enhancement, alongside encryption for [in-meeting chat messages](https://workspaceupdates.googleblog.com/2023/05/client-side-encryption-for-chat-messages-in-google-meet.html), [co-host support](https://workspaceupdates.googleblog.com/2024/03/google-meet-cohost-support-client-side-encrypted-meetings.html), and the ability to [join an encrypted meeting from a mobile device.](https://workspaceupdates.googleblog.com/2023/08/mobile-support-client-side-encryption-meet.html) For more information about client-side encryption for Google Meet, see our [original announcement](https://workspaceupdates.googleblog.com/2022/08/client-side-encryption-for-google-meet.html).

### Getting started

- **Admins:** Admins will need to [update their IdP/KACLS configurations](https://support.google.com/a/answer/10743588) to open up for external participants and determine which third-party Identity Providers they can use to join a client-side encrypted meeting. Visit the Help Center for more information on [providing external access to client-side encrypted content](https://support.google.com/a/answer/10745596?hl=en).
- **End users:** 
- **Organizing encrypted calls:** To turn on client-side encryption for a meeting, go to a calendar event with Meet video conferencing, navigate to *Settings (cog-wheel  icon) > Security and select “Add encryption”*.
- Contact your administrator to learn about your organization's policies and which external identity services and guests have been configured to allow access. Visit the Help Center to learn more about [inviting participants to client-side encrypted meetings](https://support.google.com/meet/answer/11605714?co=GENIE.Platform%3DDesktop&oco=1).
- Note that only directly invited participants can join client-side encrypted meetings.
- **Joining encrypted calls:** External users will validate their identity using a method supported by the Identity Provider. Authentication methods vary between providers. Some common options could be to log in with an account from e.g. Google or Microsoft, or by receiving an email with a one-time password. Visit the Help Center to learn more about [client-side encrypted meetings](https://support.google.com/meet/answer/11605714).

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1-3 days for feature availability) beginning on Apr 23, 2024

### Availability

Available to Google Workspace:

- **Enterprise** Plus
- **Education** Standard and Plus

### Resources

- [Google Workspace Admin Help: Provide external access to client-side encrypted content](https://support.google.com/a/answer/14757842)
- [Google Workspace Admin Help: Connect to your identity provider for client-side encryption](https://support.google.com/a/answer/10743588)
- [Google Workspace Admin Help: Turn client-side encryption on or off](https://support.google.com/a/answer/10745596)
- [Google Workspace Admin Help: About Client-side encryption](https://support.google.com/a/answer/10741897)
- [Google Meet Help: Learn about Meet Client-side Encryption (CSE)](https://support.google.com/meet/answer/11605714)
- [Workspace Updates Blog: Improving data privacy with Client-side encryption for Google Meet](https://workspaceupdates.googleblog.com/2022/08/client-side-encryption-for-google-meet.html)
- [Workspace Updates Blog: Stronger data security and privacy with Google Workspace Client-side encryption](https://workspaceupdates.googleblog.com/2022/03/stronger-data-security-and-privacy-with.html)
