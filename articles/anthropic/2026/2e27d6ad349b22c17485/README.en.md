# Microsoft 365 connector write tools to turn on by default

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-09

Starting December 9, write tools that were previously off by default and had not been blocked by an administrator would gradually turn on with “Always ask” for eligible Team and Enterprise organizations that first added the Microsoft 365 connector before November 9. Blocked tools and connectors would remain blocked. If a tool was set to “Always allow,” Claude could use it without asking first, including in “Automatically approve” mode and some scheduled tasks. Administrators could review and block tools in Connectors; saving immediately enabled unblocked tools and could reactivate members’ earlier Always allow choices.

## Practical use

Organizations can inventory write permissions before the change, block unwanted tools, and review existing automatic approvals to reduce unexpected write operations.

## Evidence and limitations

The change applied only to the specified plans, connector-addition dates, and unblocked-tool cohort. Always allow could bypass human confirmation, so scheduled tasks and similar scenarios required separate permission-risk review.

[Source](https://claude.com/changelog/microsoft-365-write-tools-turning-on)
