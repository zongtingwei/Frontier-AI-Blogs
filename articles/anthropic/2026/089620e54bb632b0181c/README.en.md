# Claude Enterprise Analytics API Adds Cost Reporting

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-07

The post announced that the Claude Enterprise Analytics API returned token usage and USD cost for spend tracking beyond dashboards, CSV exports, and monthly bills, with data suitable for chargeback, BI tools, and invoice reconciliation. The user_usage_report and user_cost_report endpoints reported by user, while usage_report and cost_report showed totals over time. The beta endpoints served Claude Enterprise organizations on consumption plans; for seat-based plans, cost data covered only extra usage. A Primary Owner enabled API access and created a key with the read:analytics scope.

## Practical use

Enterprises could aggregate usage and cost by user or over time and feed the data into internal chargeback, business-intelligence, and invoice-reconciliation workflows.

## Evidence and limitations

The endpoints were in beta for consumption-plan organizations; seat-based reporting included only extra-usage costs rather than full seat costs, and access required Primary Owner configuration.

[Source](https://claude.com/changelog/analytics-api-cost-beta)
