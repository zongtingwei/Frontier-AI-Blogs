# Audit End-User SAML Events in the Admin Console

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-06-27

Google Apps for Work acted as a SAML 2.0 Identity Provider enabling Single Sign-On to enterprise cloud applications. Previously the Admin console only tracked admin creation, modification, and deployment of SAML apps; this launch added auditing of end-user events—successful and failed SAML logins—under Reports > Audit > SAML, with error type information and OU-level filters for search. Rollout was gradual, potentially taking longer than 3 days.

## Practical use

Admins can use the SAML audit trail to debug SSO runtime errors and monitor user login events, narrowing searches with OU filters.

## Evidence and limitations

Admins only; a 2016 Admin console feature announcement, and an audit addition rather than a change to how SAML authentication itself works.

[Source](https://workspaceupdates.googleblog.com/2016/06/audit-end-user-saml-events-in-admin.html)
