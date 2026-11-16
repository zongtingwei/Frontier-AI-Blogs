# Comprehensive Audit Logs for Gemini Notebook in the Workspace Admin Console

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-03

Google Workspace administrators can now access comprehensive audit logs for Gemini Notebook in the Admin console, covering a wide range of user actions including notebook visibility, user identity, IP address, and resource context. Logs can be reviewed in the security investigation tool and audit and investigation tool, or exported to BigQuery (disabled by default until turned on). The blog notes that while audit log storage follows standard Workspace regional routing policies, Gemini Notebook user data—notebooks, sources, and chat histories—is stored globally and does not currently support data regionalization. Rollout began September 3, 2026, for customers with access to the relevant investigation tools.

## Practical use

Helps administrators audit Gemini Notebook usage and data access across their organizations for regulatory compliance, understanding collaboration patterns, and protecting company data.

## Evidence and limitations

Only available to Workspace customers with access to the security investigation tool and audit and investigation tool; BigQuery export is disabled by default; Gemini Notebook user data does not support data regionalization.

[Source](https://workspaceupdates.googleblog.com/2026/08/introducing-comprehensive-audit-logs-for-Gemini-Notebook-in-the-Workspace-Admin-console.html)
