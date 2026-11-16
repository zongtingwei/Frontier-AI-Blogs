# Import and convert sensitive Excel files into client-side encrypted Sheets

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-02-26

The blog announces general availability for importing sensitive Excel files into client-side encrypted Google Sheets. Users can collaborate across Excel and Sheets while retaining the key-control benefits of client-side encryption. Only .xlsx files are supported; unsupported Excel features are ignored during import, with a 100 MB file limit and a maximum of 10 million imported cells. Administrators can enable client-side encryption at the domain, organizational-unit, or group level.

## Practical use

Teams can process sensitive Excel data in Google Sheets while maintaining organizational control over encryption keys and the identity service used for authentication.

## Evidence and limitations

The feature is limited to Enterprise Plus, Education Plus, and Education Standard customers. Other Excel or tabular formats are unsupported, and imports are constrained to 100 MB and 10 million cells; unsupported Excel features are ignored and client-side encryption must be enabled by an administrator.

[Source](https://workspaceupdates.googleblog.com/2024/02/import-convert-excel-files-into-client-side-encrypted-google-sheets-now-generally-available.html)
