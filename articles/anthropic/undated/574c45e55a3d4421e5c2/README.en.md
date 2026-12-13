# Wiz migrates a 50,000-line codebase with Claude Code, achieving 2x performance gains

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The DSPM team at cloud security company Wiz previously parsed PDFs in Go by running pypdf inside a sandbox, which limited performance and gave inconsistent results. Engineer Levin, assisted by Claude Code, migrated the 50,000-line Python library into an 18,413-line Go codebase in roughly 20 hours (10 hours development plus 10 hours testing), versus a manual estimate of 2–3 months. After launch, PDF processing speed improved at least 2x; the team also used "polymorphic zero-knowledge debugging" to fix 20–30 issues without touching customer data, and within two days migrated a 20,000-line fastText C++ library to Go.

## Practical use

Offers a practical workflow for large-scale language migration, including feature-flag gradual rollout and privacy-preserving debugging for sensitive data, plus a viable path to using AI coding tools in place of costly manual migration when mature language libraries are lacking.

## Evidence and limitations

The figures come from a Wiz team self-reported customer case (published by Anthropic); the migration time, 2x performance gain, and 20–30x output are team estimates or self-reports and were not independently verified. Results depend on the specific codebase and team usage, and are not guaranteed to reproduce in other projects.

[Source](https://claude.com/customers/wiz)
