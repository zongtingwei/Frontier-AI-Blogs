# OSS Scanner Launches for Open-Source Projects

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-08

The changelog introduces OSS Scanner as a free, opt-in service for open-source maintainers. Enrolled projects receive regular, in-depth scans from Anthropic's strongest models, including Claude Mythos. Each report contains a self-contained reproducer, an explanation of the vulnerability, and, when available, a candidate patch. Reports come directly from the model without human review or triage, enabling faster and more frequent scans but allowing erroneous reports. Core maintainers of eligible projects enroll through a pull request to the OSS Scanner repository on GitHub. Eligibility is decided case by case based on critical impact on infrastructure and user security.

## Practical use

Maintainers can use reproducers, vulnerability explanations, and candidate patches as investigation inputs, while independently validating findings and reviewing patches before disclosure or remediation.

## Evidence and limitations

Enrollment was neither automatic nor open to every project. Model-generated reports lacked human review or triage and could be wrong, and a candidate patch was not guaranteed to exist or be correct.

[Source](https://claude.com/changelog/oss-scanner)
