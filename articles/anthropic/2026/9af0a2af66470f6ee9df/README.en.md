# Computer Use in Beta for Team and Enterprise

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-20

The blog reports that Team and Enterprise organizations could gradually enable Computer Use, allowing Claude to take screenshots and work in member-approved apps in Claude Desktop on Mac or Windows. The beta works only in the new Claude experience with Chat and Cowork unified enabled, not in Claude Code or tasks started through the separate Cowork option. It is off by default, and Owners and Primary Owners can toggle it and change App access lists that block or allow apps.

## Practical use

This provides a basis for assessing the authorization scope of desktop automation and for reviewing app lists, file risks, and the delay before access is revoked before enabling it.

## Evidence and limitations

There is no sandbox between Claude and member apps, and on-screen content could lead to unintended actions. Through approved apps, Claude can open, change, or delete files outside connected folders; folder limits and Read only do not apply. The lists have gaps, and turning the feature off or changing lists can take about an hour or longer, with existing access retained until then. It is unavailable to some organizations, including those with HIPAA-ready configuration, Zero Data Retention for Claude Code, customer-managed encryption keys, or FERPA or K-12 settings.

[Source](https://claude.com/changelog/computer-use-beta-team-enterprise)
