# Gmail data from the Security Investigation Tool becomes consistent with BigQuery

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-05-26

Google Workspace moved all Gmail log events from the Security Investigation Tool into Google Workspace logs and reports in BigQuery, creating a consistent audit-data location. The added information includes device types and post-delivery actions such as opening, deleting, clicking links, and downloading attachments. The announcement said this would give administrators a more complete view of Gmail activity in their domain and improve consistency across reporting tools.

## Practical use

Eligible administrators can query Gmail audit events centrally in BigQuery, analyze device and post-delivery activity, and use the newly added columns documented in the schema.

## Evidence and limitations

The update follows standard BigQuery pricing and was limited to Enterprise Essentials, Enterprise Standard, Enterprise Plus, Education Plus, and Education Standard; the other listed editions were excluded. The announcement describes log coverage and consistency, not improved security-detection accuracy.

[Source](https://workspaceupdates.googleblog.com/2023/05/update-gmail-data-security-investigation-tool-bigquery.html)
