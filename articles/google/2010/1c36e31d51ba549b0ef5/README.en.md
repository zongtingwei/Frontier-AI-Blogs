# Gmail Now Requires Verification of Forwarding Addresses for Filters and Autoforwarding

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2010.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2010-05-19

The blog announced that Gmail at the time began requiring users to verify they have permission to forward to a target address when setting up a forwarding filter or autoforwarding, similar to address verification for the 'custom from' feature. Premier and Education edition users were exempt for addresses in their own domain, a subdomain of it, or a domain alias configured as part of the Google Apps account; otherwise a verification email was sent to the target address. For the Email Settings API, configuring forwarding to an address requiring verification but not yet verified would fail.

## Practical use

Helps administrators understand the forwarding verification rules at the time, edition-specific exemptions, and how email lists and the Email Settings API were handled.

## Evidence and limitations

This is a historical policy change announcement from May 2010, applying to Standard, Premier, Education, and Partner Editions in all languages supported by Gmail; it does not describe current verification rules.

[Source](https://workspaceupdates.googleblog.com/2010/05/gmail-now-requires-verification-of.html)
