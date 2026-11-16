# Context-Aware Access for SAML apps available in beta

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-04-27

The blog announces an open beta of Context-Aware Access (CAA) that lets admins create granular access policies for SAML apps based on attributes including user, location, device security status, and IP address. It requires Google as the primary identity provider (IdP) and works with pre-integrated or custom SAML apps. Unlike CAA for G Suite, context for SAML apps is evaluated only at sign-in time, not continuously during the session.

## Practical use

Helps enterprise admins restrict access to third-party SAML apps, e.g., allowing CRM access only on the corporate network, cloud storage access only with encrypted devices, or limiting certain apps to specific countries, reducing unintended access risk.

## Evidence and limitations

Available only to G Suite Enterprise, G Suite Enterprise for Education, Cloud Identity Premium, and Drive Enterprise customers; CAA for SAML is enforced only at sign-in and cannot continuously evaluate context during use. The information reflects the status described in the April 2020 official blog.

[Source](https://workspaceupdates.googleblog.com/2020/04/context-aware-access-SAML-apps-google.html)
