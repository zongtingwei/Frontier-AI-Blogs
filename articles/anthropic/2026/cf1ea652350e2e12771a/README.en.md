# How Anthropic's marketing operations team uses Claude to automate reporting and campaign builds

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-08

The blog describes two members of Anthropic's marketing operations team automating their work with Claude. Ian uses scheduled tasks, a data warehouse connector, and three self-built skills (preparation, proofreading, action items) to compress the weekly marketing metrics report from one to two days of work down to at most two hours. Annabel uses a scheduling skill plus multiple specialized skills to automate campaign setup across CRM, marketing automation, and event platforms, with an independent audit agent submitting test registrations to verify the setups. Both stress that human verification remains essential, and recommend codifying repeated corrections into skills, building a proofreading skill first, and leveraging scheduled tasks.

## Practical use

Offers a concrete architecture and implementation advice for building Claude automation workflows with skills, connectors, and scheduled tasks in a marketing operations context; readers can reference its skill decomposition, audit agent, and quality-check design.

## Evidence and limitations

The efficiency improvements are company-reported with no third-party verification. The workflows depend on a specific tool stack (Salesforce, HubSpot, Swoogo, Asana, etc.), and results will vary by team and data environment.

[Source](https://claude.com/resources/articles/how-anthropics-marketing-operations-team-uses-claude-to-automate-reporting-and-campaign-builds)
