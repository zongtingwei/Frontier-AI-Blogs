# Google Calendar data loss prevention policies reach general availability

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-03

The blog announced that Google Calendar data loss prevention had moved from beta to general availability, scanning event titles, descriptions, and locations for sensitive content such as credit card or national identification numbers. Administrators could choose to audit, warn, or block creation and updates, with rules applied according to the organizational unit of the event organizer or calendar owner. The web interface provided pop-up feedback; blocked meeting updates on Android, iOS, or through the Calendar API triggered an email explaining the violation.

## Practical use

The feature supports incorporating sensitive information checks into meeting invitation workflows, with logging, warnings, or blocking configured to suit organizational needs.

## Evidence and limitations

The feature was off by default, could be enabled by organizational unit or group, and had no end-user setting. Eligible editions were Enterprise Standard/Plus, Education Fundamentals/Standard/Plus, Enterprise Essentials, and Frontline Standard/Plus. Gradual rollout started June 3, 2026, with up to 15 days for visibility. The text reported no detection accuracy results.

[Source](https://workspaceupdates.googleblog.com/2026/05/data-loss-prevention-policies-for-Google-Calendar-now-available-in-GA.html)
