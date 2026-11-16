# Google Keep Adds Audit Logs and an Administration API

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-05-27

The blog introduces audit logs for Google Keep activity and a new API. Audit logs record actions on notes, adding or removing collaborators, and uploading or deleting attachments, and can be included in automated reports through the Reports API; they do not contain note or attachment content. The Keep API, whose rollout was to begin in the following days, lets administrators and authorized apps manage organization-wide access controls.

## Practical use

Administrators can monitor Keep activity, support compliance audits, and automate reporting; developers can manage access controls for enterprise data-protection use cases.

## Evidence and limitations

Logs record that an action occurred but not the content of notes or attachments; the new API had not yet fully rolled out at the time of the blog. These features were for Google Workspace customers and not personal Google accounts.

[Source](https://workspaceupdates.googleblog.com/2021/05/keep-audit-logs-and-api.html)
