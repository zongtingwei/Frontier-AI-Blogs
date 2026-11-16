# Use security codes to log in where security keys won't work directly

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-06-25

The blog announces a new option for G Suite users to log in using security codes: one-time codes generated with a security key, usable on legacy platforms where security keys aren't directly supported, such as Internet Explorer, Safari, iOS apps, remote desktops, and applications without FIDO support. The feature is on by default for domains enforcing "Any" or "Any except verification codes via text, phone call" 2-Step Verification policies, and off by default for "only security key" domains, where admins can enable it at domain, OU, or group level.

## Practical use

Helps admins evaluate enabling security codes for workflows where security keys cannot be used directly, and shows users the flow for generating and entering codes via g.co/sc on legacy browsers.

## Evidence and limitations

The blog notes that security keys without codes provide maximum phishing protection, so organizations should evaluate needs before enabling; this is a June 2019 notice describing policies and rollout at that time.

[Source](https://workspaceupdates.googleblog.com/2019/06/security-codes-and-security-keys.html)
