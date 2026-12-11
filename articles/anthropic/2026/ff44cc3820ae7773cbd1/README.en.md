# Compliance API Beta Displays Microsoft Purview Sensitivity Labels

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-09

The blog announced that the Compliance API beta could display Microsoft Purview sensitivity labels on Word, Excel, PowerPoint, and PDF files uploaded by members to a chat or project. Labels came directly from each uploaded file, requiring no feature activation or Purview setup. For example, the Activity Feed upload event for a spreadsheet labeled Confidential could include that label's ID, while file metadata and chat message endpoints could also return labels for files in chats.

## Practical use

Allows compliance teams to associate existing sensitivity classifications with uploaded content within activity-audit and file-metadata workflows.

## Evidence and limitations

The feature was in beta and limited to the listed file types and API contexts. It exposed existing labels rather than automatically classifying files, changing labels, or enforcing remediation policies.

[Source](https://claude.com/changelog/compliance-api-sensitivity-labels-beta)
