# Plugins Automatically Connect When Members Log In to Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-03

The post says administrators on eligible Team and Enterprise plans could configure a plugin once, even without an identity provider, and members with matching email addresses connected automatically when logging in to Claude. Claude checked organization membership and matched members by email, not SSO, MFA, or the connected application's sign-in rules. When someone left, Claude stopped signing them in, but access already granted by a service lasted until it expired, so the person also had to be removed from that service before their email address was reused. Setup required choosing Managed authorization, selecting Claude-issued, and having an administrator of the connected application add the issuer URL as a trusted issuer. Plugin developers could add support for the mechanism.

## Practical use

It centralizes plugin connection for members and provides concrete offboarding checks for lingering service access and email reuse.

## Evidence and limitations

Auto-connect was in beta and worked only with connectors whose providers supported it. It did not verify SSO, MFA, or application sign-in rules, and previously granted access did not end immediately when a member left.

[Source](https://claude.com/changelog/plugins-auto-connect-at-login)
