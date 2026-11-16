# Session length controls for Google Cloud Console and gcloud CLI (beta)

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-09-16

The blog announced a public beta letting G Suite, GCP, and Cloud Identity admins set a fixed session duration for the Cloud Console, the gcloud command-line tool, and other apps requiring Cloud admin scopes, after which users must re-authenticate. Settings can be customized per organizational unit, found at Admin console > Security > Google Cloud session control (Beta), and are OFF by default.

## Practical use

Admins can enforce re-authentication on a fixed schedule to reduce the risk of sensitive data exposure if a device is compromised; options include predefined or custom durations and requiring a password or a security key.

## Evidence and limitations

Admin-only configuration; the control is fixed-time, not activity-based (no idle detection); with third-party SAML identity providers, users may be transparently reauthenticated if their IdP session is valid; affected mobile apps may not work properly; the rollout was then expected to finish by October 11, 2019.

[Source](https://workspaceupdates.googleblog.com/2019/09/session-length-for-google-cloud-console-login.html)
