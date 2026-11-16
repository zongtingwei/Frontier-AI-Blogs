# Client-side encrypted bulk imports through the Drive API reach general availability

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-04

The blog announced that client-side encrypted bulk imports through the Drive API had moved from beta to general availability, supporting migration of sensitive files from cloud and on-premises sources into Google Workspace. Content is encrypted with customer-managed keys before import, with the aim of maintaining the client-side encryption model through migration and the document lifecycle; Google provided generalized sample code that customers could customize. The feature was on by default at the time, but administrators or authorized users still needed to call the API, and Drive had no corresponding end-user setting.

## Practical use

This provides a technical reference for moving away from legacy third-party storage and designing bulk file migrations that encrypt content before import.

## Evidence and limitations

Availability applies to client-side encryption customers on Enterprise Plus, Education Standard/Plus, and Frontline Plus. The source provides no test data on migration throughput, file compatibility, or actual deployment outcomes.

[Source](https://workspaceupdates.googleblog.com/2026/05/now-generally-available-bulk-import-using-client-side-encryption-and-the-Drive-API.html)
