# Gmail API: New endpoints for settings

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-07-07

The blog announces new Gmail API endpoints for managing settings, covering filters, forwarding addresses and auto-forwarding, IMAP and POP settings, send-as aliases, signatures, and the vacation responder. Developers can now retrieve and update signatures for send-as aliases, configure forwarding to external addresses, configure aliases that send through external providers, use HTML in vacation messages, and manipulate settings for gmail.com accounts. The update effectively replaces the Admin SDK Email Settings API, deprecated the same day and turned down fully on July 7, 2017.

## Practical use

Developers can automate tasks like updating user signatures daily or enabling 'Out of Office' auto-replies, and port existing Email Settings API integrations using the official migration guide.

## Evidence and limitations

Most settings endpoints are available to any Google Apps or Gmail account, but sensitive operations such as modifying send-as aliases or forwarding are restricted to service accounts with domain-wide authority; mailbox delegate management was planned; based on a 2016 announcement, so current API status should be verified in official docs.

[Source](https://workspaceupdates.googleblog.com/2016/07/gmail-api-new-endpoints-for-settings.html)
