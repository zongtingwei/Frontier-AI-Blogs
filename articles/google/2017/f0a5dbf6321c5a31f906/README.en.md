# Easily create, delete, and rotate the X.509 certificates used with your SAML apps

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-08-02

The blog announces self-service management of X.509 certificates for SAML applications in the Admin console. Administrators can view certificates in use, identify those nearing expiration, create new certificates, and assign them to applications. Certificates are associated with SAML applications when first installed and have a five-year lifetime; after expiration, users cannot sign in to the associated application through SAML-based SSO. Only super admins can view expiration status and take action.

## Practical use

Administrators can rotate certificates directly when they are nearing expiration or may have been compromised, reducing reliance on Google Support and helping prevent SAML sign-in interruptions.

## Evidence and limitations

Only super admins can view expiration status and manage certificates; the feature targets administrators and uses a gradual rollout. The source does not describe downtime, notifications, or rollback behavior during rotation.

[Source](https://workspaceupdates.googleblog.com/2017/08/easily-create-delete-and-rotate-x509.html)
