# Preparing Your Security Program for AI-Accelerated Offense

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-10

Anthropic's security team, drawing on Project Glasswing experience, offers seven defensive recommendations: shorten patch windows using the CISA KEV catalog and EPSS prioritization, prepare for an order-of-magnitude increase in vulnerability reports, add static analysis and AI-assisted code review in CI, proactively scan your own codebases for existing vulnerabilities, adopt 'assume breach' designs such as zero trust and hardware-bound credentials, maintain an exposure inventory and use AI for external red teaming, and shorten incident response times. The post also provides quality standards for submitting vulnerability reports to open source maintainers, plus a simplified action checklist for small organizations without security teams.

## Practical use

Security teams can audit themselves directly against the seven recommendations; the post includes reference framework tables for KEV, EPSS, SLSA, OpenSSF Scorecard, and MITRE ATT&CK, useful for patch prioritization processes, AI vulnerability scanning pilots, and emergency change authorization workflows.

## Evidence and limitations

The claim that vulnerability discovery volume will rise sharply within 24 months is an official prediction, not measured data. Descriptions of AI-assisted scenarios (automated triage, patch generation, autonomous red teaming) are based on Anthropic's own observations without specific quantitative results, so adopters should verify independently; the model name Claude Mythos Preview reflects release information at the time.

[Source](https://claude.com/resources/articles/preparing-your-security-program-for-ai-accelerated-offense)
