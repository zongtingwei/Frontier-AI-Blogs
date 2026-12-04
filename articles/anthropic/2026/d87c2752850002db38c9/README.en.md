# Blocking files and email by sensitivity label becomes generally available

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-02

The blog announced general availability of sensitivity label blocking on the Enterprise plan. Organizations can select Microsoft Purview labels to block so Claude will not read labeled files and email in the Microsoft 365 connector, or in Word, Excel, PowerPoint, and Outlook when members sign in with an account in their Claude organization. The setting is off by default and is enabled by an Owner under Organization settings > Data and privacy > Blocked sensitivity labels; it applies to everyone using the connector with an account from the Microsoft tenant, including people outside the Claude organization.

## Practical use

Enterprise administrators can centrally specify sensitivity labels that Claude must not read, adding a data-protection layer for Microsoft 365 and Office application integrations.

## Evidence and limitations

This is a best-effort filter dependent on labels reported by Microsoft. It does not cover all files or surfaces and should not replace organizational access controls. It is unavailable to some organizations, including those with HIPAA enabled; the Help Center details unchecked items and other eligibility restrictions.

[Source](https://claude.com/changelog/sensitivity-label-blocking-generally-available)
