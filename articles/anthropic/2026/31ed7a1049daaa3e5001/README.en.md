# Claude Enterprise Project Tags Group Spend by Cost Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-06

The changelog says Claude Enterprise project tags could report spend against codes already used by finance teams, such as charge codes or client-matter numbers. An Owner created a tag in Organization settings, anyone who could edit a project set its value, and spend was grouped by tag under Usage > Spend by project. Tags covered chat and Cowork within a project, plus terminal or desktop Claude Code after adding the project ID to `settings.json` as `attributionProject`. The beta was already enabled for eligible organizations, but Claude Code on the web, Claude in Slack, Claude in Chrome, and the Claude API were not covered. Work outside a project and earlier spend were not tagged, so tags had to be set before work began.

## Practical use

Organizations could map Claude usage costs to existing financial or client-matter codes for project-level spend grouping and reconciliation, with an explicit attribution setting for Claude Code.

## Evidence and limitations

Web Claude Code, Slack, Chrome, and API usage were excluded, and historical or out-of-project spend could not be tagged. Some organizations were excluded, including those with HIPAA configurations, customer-managed keys, zero or minimal data retention, or data stored outside the US.

[Source](https://claude.com/changelog/project-tags)
