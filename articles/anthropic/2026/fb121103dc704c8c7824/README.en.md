# Multi-agent coordination patterns: Five approaches and when to use them

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-10

The article compares five coordination patterns — generator-verifier, orchestrator-subagent, agent team, message bus, and shared state — matching them respectively to clear acceptance criteria, bounded task decomposition, long-term independent work, event-driven workflows, and collaborative knowledge accumulation. Selection hinges on context retention duration, task dependencies, and information flow; it also analyzes risks such as verifier failure, coordination bottlenecks, resource conflicts, routing misses, and non-converging loops. The author recommends starting with the simplest viable pattern — orchestrator-subagent for most cases — then evolving or combining patterns based on actual bottlenecks.

## Practical use

Useful for architecture reviews: choose a coordination approach based on task independence, context lifecycle, and information-sharing needs, and design acceptance and termination criteria in advance.

## Evidence and limitations

The content is architectural experience and example analysis, with no unified performance benchmarks across the five patterns. Also, removing the coordinator via shared state does not prove the overall system has no single point of failure.

[Source](https://claude.com/resources/articles/multi-agent-coordination-patterns)
