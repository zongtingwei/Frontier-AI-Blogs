# Use Connected Sheets with VPC-SC protected data, improved Cloud Audit Logs for Connected Sheets events

Source: https://workspaceupdates.googleblog.com/2022/05/use-connected-sheets-with-vpc-sc-protected-data.html

### What’s changing

BigQuery datasets that are behind a perimeter created by [VPC Service Controls](https://cloud.google.com/vpc-service-controls) can now be accessed using [Connected Sheets](https://support.google.com/a/answer/9604541).

We’ve also made improvements to the Connected Sheets logging in the [Cloud Audit Logs](https://cloud.google.com/bigquery/docs/reference/auditlogs). See the “Additional details” section below for more information.

### Who’s impacted

Admins and end users

### Why you’d use it

This change gives [VPC Service Controls Admins and Editors](https://cloud.google.com/vpc-service-controls/docs/access-control) the ability to allow members of your organization to access, collaborate on, and generate insights from VPC Service Controls protected data via Connected Sheets.

### Additional details

By default, Connected Sheets cannot access BigQuery data that is protected by VPC Service Controls; however, VPC Service Controls perimeters can now be configured to allow queries issued through Connected Sheets to succeed. This configuration can only be changed by VPC Service Controls Admins and Editors.

**Improved Connected Sheets logging**

Whenever BigQuery data is accessed in Connected Sheets, entries are recorded for who accessed the data and when in [Cloud Audit Logs](https://cloud.google.com/logging/docs/audit).

Now, the [Cloud Audit Logs](https://cloud.google.com/logging/docs/audit) additionally includes the ID of the spreadsheet that generates the BigQuery data access.  Every spreadsheet has a [unique ID](https://developers.google.com/sheets/api/guides/concepts) containing letters, numbers, hyphens, or underscores, which can be found in the Google Sheets URL.  Use [this documentation](https://cloud.google.com/bigquery/docs/reference/auditlogs/rest/Shared.Types/BigQueryAuditMetadata) to learn more about where to find this additional information in the Cloud Audit Logs.

### Getting started

- **Policy Admins and Policy Editors:** Visit the Help Center to learn more about [configuring your VPC Service Controls perimeter to allow queries issued through Connected Sheets](https://cloud.google.com/bigquery/docs/connected-sheets#vpc-service-controls).
- **End users:** When configured properly as described above, Sheets users can query VPC Service Controls-protected BigQuery data via Connected Sheets just like they ordinarily would query non-VPC Service Controls-protected data. Visit the Help Center to learn more about [using Connected Sheets with BigQuery data](https://support.google.com/docs/answer/9702507).

### Rollout pace

- [Rapid Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on May 19, 2022
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on May 30, 2022

### Availability

- Available to all Google Workspace customers
- Available to users with personal Google Accounts
- Not available to legacy G Suite Basic and Business customers
