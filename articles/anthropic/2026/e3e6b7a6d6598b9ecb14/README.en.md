# OSS Scanner: Early results and updates

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-22

Anthropic's blog presents early data from OSS Scanner, its opt-in open source vulnerability scanning tool. 594 projects enrolled, and as of December 15, 2026 the tool sent 85,077 reports; maintainers patched 25% of findings (36% for high/critical severity), with median fix times of 6.6 days (4.7 days for critical). External expert review found 99% of high/critical findings met coordinated vulnerability disclosure criteria and 78% agreement on severity ratings; 84% of reports included at least one Claude-reviewed patch, with unmodified merged Claude patches showing only a 0.2% rollback rate within 14 days. Estimated total API cost was $8.7 million, roughly $79 per report.

## Practical use

Provides real-world performance data on automated vulnerability discovery, severity rating, and patch generation, plus quantified methods for assessing false positives and patch quality, and new features driven by maintainer feedback (GitHub Security Advisory reporting, dependency risk notifications, severity truncation).

## Evidence and limitations

Data is company self-reported from opt-in projects, so self-selection bias may inflate patch rates (more active maintainers fix more); patch quality comparisons may be confounded (maintainers may handle harder issues themselves); repeated scans of the same version vary by about 11%, and receiving no finding does not mean a project has no vulnerabilities.

[Source](https://www.anthropic.com/research/oss-scanner-dec-2026)
