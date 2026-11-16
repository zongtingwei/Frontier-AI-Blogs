# Adding Support for Service Accounts in Google Groups

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-08-27

The blog announced full beta support for service accounts in Groups: service accounts from primary and secondary domains can be added without enabling the "Allow external members" setting; the service account member type is shown on the Groups page and audit logs in the Admin console; and membership can be added, removed, and managed via the Admin console and the Cloud Identity Groups API. This builds on the Cloud Identity Groups API beta and service account use without domain-wide delegation, and does not affect Admin SDK Group APIs.

## Practical use

Admins and developers can use service accounts with Groups to automate user management, manage migrations, and integrate G Suite with other apps and tools without domain-wide delegation.

## Evidence and limitations

Beta stage, aimed at admins and developers with no end-user impact; Google notes the feature does not affect Admin SDK Group APIs.

[Source](https://workspaceupdates.googleblog.com/2020/08/service-accounts-in-google-groups-beta.html)
