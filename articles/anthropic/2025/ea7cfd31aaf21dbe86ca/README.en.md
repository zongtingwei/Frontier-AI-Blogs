# How we built our multi-agent research system

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-13

Anthropic describes the multi-agent system behind its Claude Research feature: a LeadResearcher analyzes queries and decomposes tasks, spawns parallel subagents that each search independently, and a CitationAgent handles source attribution. In internal evaluations, a multi-agent system using Claude Opus 4 as the lead agent and Claude Sonnet 4 as subagents outperformed single-agent Claude Opus 4 by 90.2%; on the BrowseComp benchmark, token usage explained about 80% of performance variance. The post covers prompt engineering principles (teaching the orchestrator to delegate, scaling effort to query complexity, parallel tool calls) and production reliability engineering practices.

## Practical use

Offers concrete, reusable architecture patterns, prompt engineering techniques, and evaluation methods for multi-agent systems, including LLM-as-judge rubrics, small-sample rapid-start evaluation, error recovery, and rainbow deployment.

## Evidence and limitations

Performance figures come from Anthropic's internal evaluations and the BrowseComp benchmark, i.e., company-reported results. The system ran subagents synchronously at the time, a bottleneck, and the authors note that low-parallelism tasks such as coding are not a good fit for this architecture.

[Source](https://www.anthropic.com/research/multi-agent-research-system)
