# Claude Enterprise supports Microsoft Purview sensitivity labels (MIP)

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-09

Claude Enterprise adds support for Microsoft Purview sensitivity labels. Admins can block labeled files and emails via the Microsoft 365 connector and Office add-ins; file inspection in reasoning hooks (beta) can allow or reject files uploaded to chats and projects based on labels or content; and Compliance API upload events now include a label ID field for SIEM ingestion. The Security Center is also generally available for Claude Enterprise, and the Admin API and Compliance API (beta) expose organizational connector configuration.

## Practical use

Enterprise security admins can connect existing MIP label policies to Claude usage: configure an Entra tenant to block content by label, set file inspection rules in their own data security tooling, create alerts for specific label IDs (e.g., Highly Confidential), and use the Security Center to review configuration against Anthropic best practices.

## Evidence and limitations

Label blocking relies on labels reported by Microsoft and does not cover all files or interfaces; file inspection is off by default for existing reasoning hooks customers and does not cover all files or Claude surfaces. The Compliance API label ID covers only some labels and uploads for Word, Excel, PowerPoint, and PDF; connector visibility does not apply to HIPAA-ready organizations. Label blocking is generally available, while file inspection, the Compliance API label ID, and connector visibility are beta, with availability varying by organization.

[Source](https://claude.com/resources/articles/microsoft-purview-sensitivity-labels)
