# Claude Enterprise Admin API Supports Spend Limits

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-18

The post announced that Claude Enterprise admins could manage member spend limits and approve or deny increase requests through the Admin API, enabling integration with their own approval tools, and that these features had moved from public beta to general availability. Admins could read each member's effective limit, its source, and month-to-date spending, and set or clear per-user overrides; the API was limited to Claude Enterprise organizations, with the Primary Owner creating an Admin API key with spend limits scopes.

## Practical use

Organizations could incorporate member-limit queries, overrides, and increase approvals into their own automated workflows while retaining information on limit sources and monthly spending.

## Evidence and limitations

Access was restricted to Claude Enterprise organizations and required a suitably scoped key from the Primary Owner; no endpoints, request formats, default amounts, or approval timelines were supplied.

[Source](https://claude.com/changelog/spend-limits-api)
