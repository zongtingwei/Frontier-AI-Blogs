# Shorter Default Session Lengths to Improve Google Cloud Security

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-03-15

The blog introduced a 16-hour default session length for existing Google Cloud customers, including customers previously configured with “Never Expire.” When a session expires, users must sign in again; administrators can set organization-level durations from 1 to 24 hours, choose reauthentication requirements, and exempt specific trusted applications. The control applies to the Google Cloud console, the gcloud command-line tool, and other applications requiring Google Cloud scopes.

## Practical use

This can limit continued access after credentials or devices are compromised and support cloud security and compliance management. Administrators can tailor policies by organization and address compatibility with third-party SAML identity providers and server-to-server applications.

## Evidence and limitations

This was a historical blog update for connections to Google Cloud services, not connections to Google services such as Gmail. A third-party IdP may transparently reauthenticate users while its session remains valid; some applications may not handle reauthentication well and may need separate evaluation or trusted-list exemption.

[Source](https://workspaceupdates.googleblog.com/2023/03/google-cloud-session-length-default-update.html)
