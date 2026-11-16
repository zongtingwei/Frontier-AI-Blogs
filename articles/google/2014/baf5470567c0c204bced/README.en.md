# New features in Admin SDK: Custom user attributes, and opening up access to all domain users

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2014.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2014-09-23

The blog introduces two Directory API updates: custom user attributes (e.g. projects, desk number, job level, hiring date) that support various data types and single or multi values, can be configured as public to the domain or private to admins and the user, and once defined behave like regular profile fields for get, set, and search; and opening read access to the Directory API so any domain user (not just admins) can read any user's profile, while respecting ACL and profile sharing settings.

## Practical use

Helps developers build business applications such as corporate yellow pages, expense approval, or vacation management using custom attributes and domain-wide profile reads.

## Evidence and limitations

Describes Admin SDK features as of 2014; custom attributes require schema definition first, and the open read access remains constrained by ACL and profile sharing settings.

[Source](https://workspaceupdates.googleblog.com/2014/09/new-features-in-admin-sdk-custom-user.html)
