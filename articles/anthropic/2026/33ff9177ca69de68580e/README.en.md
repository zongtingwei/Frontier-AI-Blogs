# Government of Alberta uses Claude to find and fix cybersecurity vulnerabilities across government systems

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-06

The Government of Alberta used Claude Code, Opus, and Sonnet to review government systems; per Anthropic's official case study, about 50 parallel agents assessed 466 million lines of code in 20 hours. The workflow first flags issues with a rules engine, then models review and pinpoint files and line numbers; fixes, added tests, and some legacy system rebuilds went live only after engineer review and approval. The team also set up a continuous security review agent, while consolidating 185 legacy apps into 16 reusable ones remains a later plan.

## Practical use

Offers a process reference for governing large legacy systems: combining rule-based screening with model review, locating findings, adding tests before fixes, and keeping human release approval.

## Evidence and limitations

The scan scale and timing come from the case study, and the claim that traditional methods would take about 6.5 years is a team estimate. The article gives no vulnerability counts, false positive/negative rates, or independent verification, and completing a scan does not mean all security issues are resolved.

[Source](https://www.anthropic.com/news/alberta-government-claude-cybersecurity)
