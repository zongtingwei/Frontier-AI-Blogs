# Block files and email from Claude by sensitivity label

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-18

Anthropic announced a public beta feature that lets organizations select Microsoft Purview sensitivity labels so Claude will make a best effort not to read Microsoft 365 files and email carrying those labels. It is rolling out gradually to Enterprise plans and requires an Owner to connect the Microsoft tenant in organization settings and add sublabels individually. Label blocking covers only Word, Excel, PowerPoint, PDF, and MP4 files in the connector, plus Word, Excel, PowerPoint, and Outlook plugin scenarios.

## Practical use

Helps enterprise admins understand how to configure Purview sensitivity label blocking in Claude, the setup steps and scope, and gaps to know before deployment (e.g., Teams and SharePoint pages are not covered).

## Evidence and limitations

The enforcement is best-effort: it relies on self-reported labels, so unlabeled or mislabeled content may not be blocked; HIPAA-ready configurations and some organizations are not yet supported; Claude may read blocked content if the plugin label list fails to load, and metadata like file names and email subjects may still be visible. The feature supplements rather than replaces an organization's own data protection controls.

[Source](https://claude.com/changelog/block-files-and-email-by-sensitivity-label)
