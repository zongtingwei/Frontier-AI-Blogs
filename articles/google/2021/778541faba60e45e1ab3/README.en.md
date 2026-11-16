# Enhanced admin controls for Gmail IMAP

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-03-02

The blog announced that admins can enable Gmail IMAP and Gmail POP separately and control IMAP access on a per-app basis in the Admin console. A new option allows specifying a list of OAuth IDs as approved IMAP clients; by default all IMAP clients are allowed, and only clients supporting OAuth can be restricted. The feature is off by default, can be enabled at the domain or OU level, and began gradual rollout on March 2, 2021.

## Practical use

Admins can tighten or refine IMAP/POP access policies for mail clients, for example allowing only default mail apps, reducing risk from unauthorized clients.

## Evidence and limitations

Off by default and requires admin enablement; only OAuth-supporting IMAP clients can be restricted; available to specific Google Workspace and G Suite editions but not Google Workspace Essentials; no end-user setting.

[Source](https://workspaceupdates.googleblog.com/2021/03/enhanced-admin-controls-for-gmail-imap.html)
