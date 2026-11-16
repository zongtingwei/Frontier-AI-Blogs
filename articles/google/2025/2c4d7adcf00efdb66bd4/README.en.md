# Google Meet logs add encryption type for call endpoints

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-07

The blog introduced an encryption_type field in Google Meet log events to distinguish standard cloud encryption from client-side encryption at a call endpoint; administrators could also retrieve the values cloud_encryption or cse_encryption through the Admin Reports SDK API. The update was rolling out to Rapid Release and Scheduled Release domains at the time, with access through the audit and investigation tool for all Workspace customers and through the security investigation tool for select customers.

## Practical use

Administrators could inspect the recorded encryption type for individual call endpoints and include the field in audit queries or reports through the API.

## Evidence and limitations

The update adds log visibility; the source does not state that it changes encryption settings or enforces client-side encryption, nor does it specify historical log backfilling or a completion date. The security investigation tool was limited to select Workspace customers.

[Source](https://workspaceupdates.googleblog.com/2025/08/meet-cse-audit-log-encryption-type.html)
