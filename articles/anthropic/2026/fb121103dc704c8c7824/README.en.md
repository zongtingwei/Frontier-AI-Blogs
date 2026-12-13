# Multi-agent coordination patterns: Five approaches and when to use them

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-10

The blog describes five multi-agent coordination patterns—generator-verifier (quality checking), orchestrator-subagent (task decomposition), agent teams (parallel long-running subtasks), message bus (event-driven pipelines), and shared state (collaborative state sharing)—explaining each one's mechanics, when it fits, and why it fails. It contrasts the patterns with examples like code review, codebase migration, and security operations, and offers guidance on choosing and evolving patterns based on structural questions such as how tasks decompose, how predictable the workflow is, and how long context must persist.

## Practical use

Useful for matching a coordination pattern to a concrete scenario when selecting an architecture for a multi-agent system: generator-verifier for quality-critical work with clear standards, orchestrator-subagent for fixed workflows, message bus for event-driven and ecosystem-expanding cases, and shared state for collaborative research. The blog recommends starting with orchestrator-subagent in most cases and evolving after observing bottlenecks.

## Evidence and limitations

The content reflects the Claude team's engineering experience and is a reference methodology without quantitative benchmarks or production validation data. The examples are illustrative scenarios, and the deeper case studies the blog promises are not included in this article.

[Source](https://claude.com/resources/articles/multi-agent-coordination-patterns)
