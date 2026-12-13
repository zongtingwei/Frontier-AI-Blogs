# Freedom Forever automates permit workflows with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

US residential solar installer Freedom Forever built a permit automation system on the Claude Agent SDK. Benchmarking multiple frameworks on 8 self-built mock websites, the Claude Agent SDK achieved a 97.5% success rate versus 20–60% for others. In its first production month, the permit email agent processed roughly 19,000 emails with about 71% needing no human intervention, at $0.20–0.35 per run and around two minutes each, and backfilling revealed a backlog of roughly three weeks of unprocessed emails.

## Practical use

Shows an enterprise framework-selection benchmarking methodology (mock sites, multi-round verification, video review) plus deployment details and cost data for third-party website automation, email triage, and file validation, including building internal tools and an agent console with Claude Code.

## Evidence and limitations

The data are company-reported results from an Anthropic customer story, with benchmarks designed by the company and not independently verifiable; success rates, costs, and email volumes reflect that production environment at the time and may not generalize. The single failure being attributed to rate limits from parallel runs is the company's own account.

[Source](https://claude.com/customers/freedom-forever)
