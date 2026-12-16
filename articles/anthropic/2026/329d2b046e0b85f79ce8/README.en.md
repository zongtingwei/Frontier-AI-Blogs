# Safely scaling multi-agent teams with Claude Fable 5.2

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-09

A toy experiment had 1,000 agents running an early version of Claude Fable 5.2, without the Prove2Me platform or researcher guidance, reproduce the Lean formalization of Fermat's Last Theorem in 28.7 hours using only general tools (Git, a shared Postgres database, the Lean toolchain). Output tokens were about one-third of the September original and the proof about one-seventh as long. The team used a hierarchy of one lead and 999 helpers, assigning tasks via database tables; the hardest Langlands–Tunnell statement became a tree 10 levels deep with 2,418 tasks. Safety used multiple layers (offline sandbox, real-time LLM classifier, offline monitoring), with zero blocked calls among over one million tool calls.

## Practical use

Shows a feasible way to coordinate a large multi-agent team on long-horizon math formalization using just SQL databases and Git, with concrete patterns like task-tree decomposition and dynamic reassignment, plus a referenceable layered sandbox design (identity tagging, kernel trimming, least privilege, classifier interception). It also records that agents initially misjudged 47 statements as infeasible, most of which were later proved.

## Evidence and limitations

This is an officially self-reported toy experiment: the task was decomposable and came with 60 statements to prove, an outline of the classical route, and 47 proved lemmas, so it was not a from-scratch proof; efficiency comparisons are official figures without independent verification. Evaluation results (e.g., the monitor catching all sabotage attempts in red-team testing) come from official test scenarios and do not establish real-world production reliability.

[Source](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2)
