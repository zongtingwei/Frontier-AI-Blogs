# Making frontier cybersecurity capabilities available to defenders

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-20

Anthropic introduces Claude Code Security, a security scanning feature integrated into web-based Claude Code, now available in limited research preview to Enterprise and Team customers, with open-source maintainers able to apply for accelerated access. Unlike static analysis based on known patterns, it mimics how a security researcher works, understanding code interactions and data flows to find complex vulnerabilities such as business logic flaws and access control issues. Each finding passes multi-stage self-verification to filter false positives and comes with severity and confidence scores plus suggested patches, which require manual developer approval before fixes are applied.

## Practical use

Readers can learn how the tool differs from traditional rule-based static analysis, its multi-stage verification process, and its human approval mechanism; security teams can use this to assess its ability to find complex vulnerabilities, and open-source maintainers can apply for free accelerated access.

## Evidence and limitations

The feature is in limited research preview and restricted to Enterprise and Team customers. Anthropic reports that a team using Claude Opus 4.6 found over 500 vulnerabilities in production open-source codebases, but those vulnerabilities are still being triaged and responsibly disclosed; the tool's self-reported false-positive filtering has not been independently verified.

[Source](https://www.anthropic.com/news/claude-code-security)
