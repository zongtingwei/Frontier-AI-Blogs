# Make Specific Applications Exempt from Session Length Policy

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-11-23

Google Cloud session controls added a trusted-app exemption mechanism. Cloud Identity administrators can place specific applications on a trusted list when they do not handle reauthentication properly or use user credentials for server-to-server tasks, while session-length controls remain enabled for other GCP administrative surfaces. The feature was off by default and had to be enabled manually.

## Practical use

Useful for deploying reauthentication controls gradually while avoiding crashes or service failures in applications that cannot handle session expiration.

## Evidence and limitations

Exempted applications do not receive the session-length constraint, which can reduce the coverage of a uniform reauthentication policy. The source gives no specific session durations or application compatibility test results.

[Source](https://workspaceupdates.googleblog.com/2020/11/session-length-cloud-console-update-exempt-apps.html)
