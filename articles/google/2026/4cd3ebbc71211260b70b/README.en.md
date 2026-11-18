# Gemini-Powered Data Classification Becomes Generally Available in Google Drive

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-17

The blog says Gemini AI classification in Google Drive became generally available after open beta. Administrators can use natural-language instructions instead of manually labeling training files, test instructions to preview labels, and view near-real-time metrics for labeled-file counts, user acceptance and Drive inventory. Labels support DLP, retention and audit workflows at scale; administrators control labels, instructions and scope, authorized editors or owners can accept or modify labels, and audit logs retain these events.

## Practical use

Administrators can use the documented console path to deploy and pretest classification instructions, monitor coverage and acceptance through reports, connect labels to DLP, retention and audit processes, and identify where human review and model limits apply.

## Evidence and limitations

At the time, each organization could have one active Gemini instruction model and up to five AI classification models overall. High-quality verdicts typically required at least 50 words and 200 characters of readable or OCR-extracted text; client-side-encrypted files and non-text media without readable text were skipped, and manual or DLP labels were not overwritten. Backfill could take weeks or months, updated instructions did not rescan old files, availability was license-specific, and processing followed US or Europe data-region settings.

[Source](https://workspaceupdates.googleblog.com/2026/11/gemini-powered-data-classification-in-Google-Drive-is-now-generally-available.html)
