# Claude Desktop Browser Adds Per-Site Local Network Access

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-29

The blog announced that Claude Desktop's built-in browser allowed users to grant sites access to their local network. The first time an HTTPS site tried to reach an app on the computer or a device on the network, the user decided whether to allow it; the choice remained in a per-site Local network access setting in the browser menu. Admins on third-party deployments could block devices with builtinBrowserBlockedDomains.

## Practical use

Users can control whether a site may connect to local apps or network devices and revise the saved per-site choice. Admins of third-party deployments can also configure domain-based restrictions.

## Evidence and limitations

The described prompt applies to HTTPS sites. The admin restriction can block devices but cannot block local apps.

[Source](https://claude.com/changelog/desktop-local-network)
