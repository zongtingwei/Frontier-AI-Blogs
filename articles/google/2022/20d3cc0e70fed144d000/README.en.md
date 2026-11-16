# Google Drive DLP adds content and regional security detectors

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-02-28

Google Drive data loss prevention added more than 40 content detectors for materials such as SEC filings, legal briefs, tax documents, contracts, patents, resumes, finance forms, source code, and system logs. It also added more than 40 regional security parameters, including auth tokens, API keys, Belgium IDs, global VINs, Germany TINs, and India GST; the machine-learning detectors are pretrained and require no extra administrator training.

## Practical use

Administrators can use these detectors in policies that restrict external sharing, apply classification labels, block uploads, or warn users, helping reduce unintended exposure of sensitive content.

## Evidence and limitations

The post gives no precision, false-positive, or measured reduction in data exposure. Availability is limited to the listed Enterprise, Education, and Cloud Identity Premium editions and excludes the specified Essentials, Business, Frontline, Nonprofits, legacy G Suite, and Cloud Identity Free editions.

[Source](https://workspaceupdates.googleblog.com/2022/02/new-intelligent-content-based-detection.html)
