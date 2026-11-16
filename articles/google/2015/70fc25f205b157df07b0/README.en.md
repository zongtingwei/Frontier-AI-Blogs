# Automatic OAuth2 token revocation after password changes

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2015.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2015-12-02

The blog describes a security policy under which OAuth2 tokens for certain products would be revoked after a user or administrator changed a password, requiring devices and applications to authenticate again before accessing data. Examples of affected products included Gmail, Google Calendar, GASMO, and applications using certain Google APIs; all listed password-change methods could trigger revocation.

## Practical use

Useful for administrators assessing how scheduled password changes could affect mobile devices, sync clients, and API applications, and for planning reauthentication notices.

## Evidence and limitations

The post states that this launch was later cancelled for Google Apps customers in February 2016, with a revised launch announced on September 21, 2016. The affected scope depended on the Help Center endpoint and scope list, and no interruption rate was provided.

[Source](https://workspaceupdates.googleblog.com/2015/12/increased-account-security-via-oauth2.html)
