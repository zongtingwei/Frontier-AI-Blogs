# Google Workspace Studio support for Data Regions is now generally available

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-20

Google Workspace Studio now generally supports Data Regions, with its core execution and storage backends (including Gmail, Drive, Docs, Sheets, Calendar, Meet, and Chat integrations) following US or EU data region policies. Admins can use the Data Regions advanced setting in the Admin console to control whether users can access non-regionalized steps and generative AI features. If non-regionalized features are disabled, integrations that rely on multi-region processing (such as Google Tasks and Webhooks) and AI steps will be deactivated.

## Practical use

Admins can configure data region policies by domain, OU, or group to meet data residency compliance requirements in regulated industries such as finance, healthcare, and the public sector, and can audit regional compliance status via the Security Investigation Tool. The post lists feature coverage differences across editions (Business, Enterprise, Education, Frontline) and add-ons.

## Evidence and limitations

Coverage is limited to the US and EU regions only; disabling non-regionalized features also disables generative AI features, and both the Workspace Studio and Gemini in Workspace controls must be enabled for AI features to work. Edition availability and default settings should be checked against the official help documentation.

[Source](https://workspaceupdates.googleblog.com/2026/11/google-workspace-studio-support-for-Data-Regions-is-now-generally-available.html)
