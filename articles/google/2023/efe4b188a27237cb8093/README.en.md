# Client-Side Encryption for Google Calendar Is Generally Available on Mobile

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-07-07

Client-side encryption for Google Calendar became generally available on Android and iOS for eligible Workspace editions. With it enabled, event descriptions, attachments, and Meet data are encrypted before reaching Google servers, while the organization controls the encryption keys and the identity service used to access them; event titles, times, and guests remain under standard encryption.

## Practical use

Administrators can configure mobile Calendar client-side encryption for organizations with data-sovereignty or compliance requirements, and users can enable encryption from the shield icon when creating an event. The feature is suited to calendar collaboration that requires organizational control over keys and the identity provider.

## Evidence and limitations

The blog says the feature was off by default and limited to Enterprise Plus, Education Standard, and Education Plus. Android was available at the time, while iOS rollout began July 7, 2023; users must be signed in with the identity provider, and administrators must configure client IDs and redirect URLs for Android and iOS clients.

[Source](https://workspaceupdates.googleblog.com/2023/07/client-side-encryption-for-google-calendar-on-mobile.html)
