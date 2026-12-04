---
article_id: 089620e54bb632b0181c
source_content_hash: e9025b8684bce23bfe34b359cef6062e05b4a65015dd6283b1cd00d5b9be5b87
source_summary_hash: bb19e789444d4890791fa79b09925c271a35f232af67834b943d9d4dd2c19cab
generated_at: '2026-12-04T12:17:39+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The endpoints are in beta for Claude Enterprise organizations on consumption
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:39+00:00'
  input_hash: 7e616f4ab7e61669c855ef8fc7874dbf45c53aae7a4c9c04c94e1f4705414094
---

# Claude Enterprise Analytics API Adds Cost Reporting

The post announced that the Claude Enterprise Analytics API returned token usage and USD cost for spend tracking beyond dashboards, CSV exports, and monthly bills, with data suitable for chargeback, BI tools, and invoice reconciliation. The user_usage_report and user_cost_report endpoints reported by user, while usage_report and cost_report showed totals over time. The beta endpoints served Claude Enterprise organizations on consumption plans; for seat-based plans, cost data covered only extra usage. A Primary Owner enabled API access and created a key with the read:analytics scope.

## Practical use

Enterprises could aggregate usage and cost by user or over time and feed the data into internal chargeback, business-intelligence, and invoice-reconciliation workflows.

## Evidence and limitations

The endpoints were in beta for consumption-plan organizations; seat-based reporting included only extra-usage costs rather than full seat costs, and access required Primary Owner configuration.

[Source](https://claude.com/changelog/analytics-api-cost-beta)
