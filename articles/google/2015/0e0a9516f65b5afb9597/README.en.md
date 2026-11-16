# Admin Quarantine for Inbound and Outbound Email

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2015.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2015-02-26

The blog described the admin quarantine feature, which lets admins moderate messages meeting certain conditions (e.g., subject containing the word 'confidential') in their domain's mail traffic. Quarantined messages are not delivered to recipients but appear in the admin's quarantine review UI, where admins can allow delivery, deny delivery with or without a rejection notice, or take no action; unactioned messages expire and are removed after 30 days. Up to 20 named quarantines with unique criteria can be set up via mail flow policies (content compliance, objectionable content, etc.).

## Practical use

Enterprise admins can use this to design email moderation policies, configure multiple quarantines, and manually review sensitive or suspicious messages.

## Evidence and limitations

Feature description is based on the 2015 official blog; configuration steps require the Help Center documentation of that time, and current behavior may have changed.

[Source](https://workspaceupdates.googleblog.com/2015/02/admin-quarantine-for-inbound-and.html)
