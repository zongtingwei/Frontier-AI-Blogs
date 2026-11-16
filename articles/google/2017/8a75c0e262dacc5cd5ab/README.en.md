# Unintended External Reply Warnings in Gmail to Mitigate Unintentional Data Loss

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-05-31

The blog introduces a Gmail security feature for G Suite that warns users when replying to senders outside their domain and not in their contacts, protecting against forged messages, impersonation, and misdirected mail. When a user hits reply, Google scans the recipient list including CC; a warning appears if a recipient is external, not in Contacts, or not someone the user interacts with regularly. Users can dismiss the warning, and it won't reappear for that recipient. Secondary domains and aliases are treated as primary domains. The feature launches default on (correcting an earlier announcement that said default off) and can be toggled per organizational unit or domain in the Admin console.

## Practical use

Admins can understand the warning's trigger logic and default state, decide whether to disable it per organizational unit, and use the Help Center article to communicate expected behavior to users.

## Evidence and limitations

A 2017 announcement reflecting the trigger rules and default configuration at that time.

[Source](https://workspaceupdates.googleblog.com/2017/05/gmail-unintended-external-reply-warnings.html)
