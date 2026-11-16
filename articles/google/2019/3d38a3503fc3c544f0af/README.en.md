# Limiting Access to Less Secure Apps to Protect G Suite Accounts

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-07-29

Google announced that starting October 30, 2019, it would remove the "Enforce access to less secure apps for all users" setting from the Admin console (gone by end of year). Domains with that setting selected would automatically switch to "Allow users to manage their access," with the account-level toggle on by default for active LSA users; users who hadn't used LSAs recently would have it turned off, re-enabling at myaccount.google.com/lesssecureapps. The rationale: LSAs use only username and password, making accounts vulnerable to hijacking, so OAuth is recommended.

## Practical use

Admins can learn how the enforcement setting removal changed defaults, and the migration advice: use OAuth-based protocols like OAuth IMAP, whitelist apps, and review alternatives to LSAs.

## Evidence and limitations

Published in 2019 and describes the G Suite settings and migration plan at that time; for apps without OAuth support, users still need to enable the account-level LSA setting or contact the developer.

[Source](https://workspaceupdates.googleblog.com/2019/07/limit-access-LSA.html)
