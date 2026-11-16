---
article_id: a31ec5f8a639d1df5b05
source_content_hash: 8d244dbce5dc05a5ad8c17069a6bcbb3c8d7317cdf6ed9a6245bcae8ab889396
source_summary_hash: b80ed7c440e093a8dfa0042507fc6862dcd1ccae7791ea48c54b5536e79cbfef
generated_at: '2026-11-16T12:53:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: new endpoints for managing settings. These new endpoints cover the
  following features
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:57+00:00'
  input_hash: 3e04b6ffc5bc4cebfbeb23f2c80247f643392744229a4374b0f3854887b377a6
---

# Gmail API: New endpoints for settings

The blog announces new Gmail API endpoints for managing settings, covering filters, forwarding addresses and auto-forwarding, IMAP and POP settings, send-as aliases, signatures, and the vacation responder. Developers can now retrieve and update signatures for send-as aliases, configure forwarding to external addresses, configure aliases that send through external providers, use HTML in vacation messages, and manipulate settings for gmail.com accounts. The update effectively replaces the Admin SDK Email Settings API, deprecated the same day and turned down fully on July 7, 2017.

## Practical use

Developers can automate tasks like updating user signatures daily or enabling 'Out of Office' auto-replies, and port existing Email Settings API integrations using the official migration guide.

## Evidence and limitations

Most settings endpoints are available to any Google Apps or Gmail account, but sensitive operations such as modifying send-as aliases or forwarding are restricted to service accounts with domain-wide authority; mailbox delegate management was planned; based on a 2016 announcement, so current API status should be verified in official docs.

[Source](https://workspaceupdates.googleblog.com/2016/07/gmail-api-new-endpoints-for-settings.html)
