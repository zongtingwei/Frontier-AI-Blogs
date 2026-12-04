# Claude Enterprise Analytics API now reports cost

Source: https://claude.com/changelog/analytics-api-cost-beta

The Claude Enterprise Analytics API now returns token usage and USD cost, so you can track spend beyond dashboards, CSV exports, and the monthly bill. Send the data to chargeback, your own BI tools, or invoice reconciliation.

`user_usage_report` and `user_cost_report` show tokens and cost by user, while `usage_report` and `cost_report` show totals over time. The endpoints are in beta for Claude Enterprise organizations on consumption plans. For seat-based plans, cost data only covers extra usage.

To start, the Primary Owner turns on access at [claude.ai/admin-settings/api-access](https://claude.ai/admin-settings/api-access) and creates a key with the `read:analytics` scope.
