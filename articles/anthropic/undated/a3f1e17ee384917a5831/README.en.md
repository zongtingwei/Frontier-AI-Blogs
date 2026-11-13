# Grafana transforms observability workflows with Claude-powered multi-agent assistant

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Grafana embedded a Claude-powered multi-agent assistant in its UI sidebar, letting users generate PromQL and LogQL queries and multi-panel dashboards via natural language and investigate service issues with logs and metrics. At the time, Sonnet 3.7 handled complex technical tasks and Haiku 3 handled simpler summaries, with dedicated tools executing stepwise operations. The team reports a prototype in under a week and a full private preview in under eight weeks, aiming to lower the technical barrier to querying and visualization.

## Practical use

Provides design reference for operations assistants: choosing models by task complexity, connecting natural-language interaction to metric querying, panel editing, and investigation tools, and displaying multi-step operation processes.

## Evidence and limitations

This is a customer case without controlled measurements of query correctness, root-cause analysis accuracy, or incident recovery time. The development timeline does not prove production reliability, and further MCP integration was planned at the time.

[Source](https://claude.com/customers/grafana)
