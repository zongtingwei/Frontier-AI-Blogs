# Building agents: When to fold subagents into your main agent loop

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-22

Drawing on enterprise deployment experience, the article recommends gradually folding routing, planning, and domain subagents that share context and are frequently chained into the main loop, using on-demand loading of skills and tools to reduce information handoff loss, cost, and latency. Migration should first establish end-to-end evaluations, then merge one subagent at a time and check changes on specific tasks. Cases where context bloat degrades performance, independent parallel processing is needed, or tools and instructions conflict can still retain subagents, with clear team ownership of skills, tools, and overall quality.

## Practical use

Offers an actionable method for architectural migration: draw boundaries by context dependency and decide on merging using repeatedly run task-completion evaluations, rather than mechanically splitting by organizational department.

## Evidence and limitations

The advice is based on a subset of enterprise deployments and examples, with no unified controlled study at scale. Speed gains cannot be universally extrapolated, and merging may also break previously passing business workflows.

[Source](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)
