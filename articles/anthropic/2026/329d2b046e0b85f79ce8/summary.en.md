---
article_id: 329d2b046e0b85f79ce8
source_content_hash: c864207c37cc85a5f320276fba571a05b43509e44d00188d7c20bf977caf158c
source_summary_hash: 7d7a586e087412c326e698e01664ea8ec907bdbfd8cc585ef80374a3153a404c
generated_at: '2026-12-16T03:47:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a team of 1,000 agents running an early version of Claude Fable 5.2
  reproduced the proof
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:16+00:00'
  input_hash: c06e5c83e4d0cfce9dcd4db16bf1c57f618271717dcced1fb7d2cc9c832ede36
---

# Safely scaling multi-agent teams with Claude Fable 5.2

A toy experiment had 1,000 agents running an early version of Claude Fable 5.2, without the Prove2Me platform or researcher guidance, reproduce the Lean formalization of Fermat's Last Theorem in 28.7 hours using only general tools (Git, a shared Postgres database, the Lean toolchain). Output tokens were about one-third of the September original and the proof about one-seventh as long. The team used a hierarchy of one lead and 999 helpers, assigning tasks via database tables; the hardest Langlands–Tunnell statement became a tree 10 levels deep with 2,418 tasks. Safety used multiple layers (offline sandbox, real-time LLM classifier, offline monitoring), with zero blocked calls among over one million tool calls.

## Practical use

Shows a feasible way to coordinate a large multi-agent team on long-horizon math formalization using just SQL databases and Git, with concrete patterns like task-tree decomposition and dynamic reassignment, plus a referenceable layered sandbox design (identity tagging, kernel trimming, least privilege, classifier interception). It also records that agents initially misjudged 47 statements as infeasible, most of which were later proved.

## Evidence and limitations

This is an officially self-reported toy experiment: the task was decomposable and came with 60 statements to prove, an outline of the classical route, and 47 proved lemmas, so it was not a from-scratch proof; efficiency comparisons are official figures without independent verification. Evaluation results (e.g., the monitor catching all sabotage attempts in red-team testing) come from official test scenarios and do not establish real-world production reliability.

[Source](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2)
