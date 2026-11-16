# Project Strobe reviews third-party data access and announces the closure of consumer Google+

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-10-08

The blog described Project Strobe's review of third-party access to Google Account and Android data, announcing the closure of consumer Google+, separate permission prompts, restrictions on Gmail data uses, and tighter access to Android call logs, SMS, and contact interaction data. Google reported that a Google+ bug patched in March 2018 potentially affected up to 500,000 accounts and that up to 438 applications may have used the relevant API; it found no evidence of developer awareness or data misuse.

## Practical use

The article provides a case study in third-party API permission governance, including separate consent requests, use-based access restrictions, security assessments, and product retirement arrangements.

## Evidence and limitations

The impact estimate relied on logs from the two weeks before the patch, and specific affected users could not be confirmed. No evidence of misuse does not prove that no misuse occurred. The bug involved certain static, optional profile fields rather than posts, messages, or other data; Android permission restrictions had exceptions, and the consumer shutdown and enterprise continuation were plans at the time.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/project-strobe)
