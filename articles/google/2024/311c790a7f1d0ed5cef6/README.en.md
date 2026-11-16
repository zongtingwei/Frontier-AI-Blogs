# Allowlists and Audit Logs for URLs Accessed by Google Apps Script and Sheets

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-07-31

Google Workspace adds URL access logs and allowlists for external content accessed by Apps Script and Sheets. Admins can review accessed URLs in the audit and investigation tools, then restrict users to approved URLs for Apps Script and Sheets IMPORT functions to strengthen control over data exfiltration.

## Practical use

Administrators can use access logs to identify external data sources and create organization-wide URL allowlists for more granular governance of Apps Script and Sheets access.

## Evidence and limitations

URL access is restricted only after an allowlist is configured; without one, no URLs are restricted. Availability is limited to specified Google Workspace editions, and end users have no separate setting.

[Source](https://workspaceupdates.googleblog.com/2024/07/allowlist-and-audit-logs-for-urls-from-google-sheets-google-apps-script.html)
