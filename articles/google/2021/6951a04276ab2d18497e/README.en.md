# Specify Which Attributes Are Available for the Secure LDAP Client

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-05-05

Secure LDAP added attribute selection so administrators can choose system attributes, organization-visible public custom attributes, and private custom attributes visible only to users and administrators. System attributes cannot be disabled; private attributes may expose personal information, and attribute names must follow character and uniqueness rules. If a custom name matches an existing system attribute, the LDAP response returns the system attribute value.

## Practical use

Administrators can limit LDAP responses to the attributes needed by traditional LDAP applications connecting to Google Workspace or Cloud Identity.

## Evidence and limitations

Private custom attributes should be configured cautiously because they are exposed to the LDAP client; values for attributes whose names violate the stated rules are excluded from LDAP responses. Availability was limited to the customer editions listed in the original blog.

[Source](https://workspaceupdates.googleblog.com/2021/05/specify-available-attributes-for-secure-ldap-client.html)
