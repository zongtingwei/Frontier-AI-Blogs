# New Eight-Character Minimum Password Requirement for Google Apps

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2011.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2011-03-15

The blog introduces a new minimum password length for Google Apps domains: when administrators manage user passwords in the Control Panel, the minimum increases from 6 to 8 characters. The change affects only new passwords and password resets, not existing passwords; domains using Single Sign-On are unaffected. With password synchronization, users are unaffected if the system sends hashed passwords, while systems sending plain-text passwords are affected and are not recommended by the source.

## Practical use

Useful for checking administrator password policies, reset workflows, and whether a password-synchronization system met the historical minimum-length and transmission requirements.

## Evidence and limitations

The source does not specify stronger password-policy rules or a particular hashing scheme; the impact depends on the domain’s authentication and password-synchronization setup.

[Source](https://workspaceupdates.googleblog.com/2011/03/new-minimum-password-length-requirement.html)
