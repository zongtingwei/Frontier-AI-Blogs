# G Suite adds employee ID login challenge

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-07-03

The blog announces a new G Suite login challenge: users may be asked to verify their identity by providing their employee ID at sign-in, protecting against hijacking attempts since employee IDs are harder to guess or phish. Admins can populate employee IDs three ways: uploading directly to the Admin console, using Google Cloud Directory Sync to pull from Active Directory or LDAP, or using the Admin SDK Directory API to fill the externalIds[].type organization field; the challenge is off by default and must be enabled in the Admin console. Users with two-step verification enabled will not see this challenge.

## Practical use

Helps admins decide whether to enable the employee ID login challenge and understand deployment prerequisites (employee IDs must first be added) and user notification considerations.

## Evidence and limitations

This is a July 2018 product update announcement describing G Suite functionality at the time; applicability to current versions should be checked in official documentation.

[Source](https://workspaceupdates.googleblog.com/2018/07/employee-id-login-challenge-g-suite.html)
