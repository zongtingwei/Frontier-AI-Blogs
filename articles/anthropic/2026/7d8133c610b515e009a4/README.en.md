# The advisor strategy: Give agents an intelligence boost

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-09

The advisor strategy runs Sonnet or Haiku as the executor for tasks end to end, calling Opus as an advisor for plans, corrections, or stop signals when stuck; the advisor calls no tools and produces no user-facing output. Anthropic offers it via the advisor_20260301 server-side tool on the Claude Platform API, with model switching happening within a single /v1/messages request and usage capped via max_uses. Benchmarks show Sonnet with an Opus advisor scored 2.7 percentage points higher than Sonnet alone on SWE-bench Multilingual with 11.9% lower per-task cost; Haiku with an Opus advisor scored 41.2% on BrowseComp, more than double its solo 19.7%, while costing 85% less than Sonnet alone.

## Practical use

Developers can implement the pattern by declaring the advisor_20260301 tool in the Messages API: advisor tokens are billed separately at the advisor model rate and itemized in the usage block for tracking. It suits high-frequency tasks where intelligence and cost must be balanced, and Anthropic recommends comparing Sonnet alone, Sonnet with an Opus advisor, and Opus alone on your own evals.

## Evidence and limitations

Results come from Anthropic's official evaluations on specific benchmarks (SWE-bench Multilingual, BrowseComp, Terminal-Bench 2.0), which differ in settings like thinking toggle, system prompts, and attempt counts. The advisor tool was offered in beta (requiring the anthropic-beta: advisor-tool-2026-03-01 header), client quotes are company-reported results, and real-world effects vary by task.

[Source](https://claude.com/resources/articles/the-advisor-strategy)
