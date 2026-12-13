# Caylent Turns Months of Migration Work into Days with Claude Agent SDK

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Cloud consultancy Caylent built an agentic delivery system, Caylent Accelerate, using the Claude Agent SDK to orchestrate specialized Claude agents (manifest parsing, dialect translation, guard validation, summary generation) running in customers' own AWS accounts via Amazon Bedrock. The post reports that migrating Arborgold's 2,500 stored procedures—1,850 of which were identified as dead code—dropped from about 2,600 hours to about 220 hours, with four other migrations sped up 58% to 82%; over 85% of the 900+ person team reportedly use Claude daily.

## Practical use

Shows a concrete architecture for building a multi-agent pipeline with the Claude Agent SDK for database dialect translation and cloud migration assessment: agent behaviors defined in markdown, Haiku/Sonnet chosen per task, deterministic scripts handling precision work while Claude handles reasoning—useful as a reference for enterprises building similar agentic systems.

## Evidence and limitations

Results are self-reported from a Caylent customer case study, not independently verified; engineering-hour and cost savings are estimates; effectiveness depends on Caylent's specific migration scenarios and AWS Bedrock environment.

[Source](https://claude.com/customers/caylent)
