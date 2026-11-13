---
article_id: 4a5a40eb8a3fb4af66e2
source_content_hash: 2fe7c01c1de210a32324bfdcb99ab8e7b0bf583a98fbde2d60f2f3c4f91d26c6
source_summary_hash: cd5df5473d29b9102fbd4568a776f3b658263ee0cd634327759751beea42964d
generated_at: '2026-11-13T10:48:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Parallel workflows distribute independent tasks across multiple agents
  that execute simultaneously.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:07+00:00'
  input_hash: ac909b37265bdd0a7c0f55da2c7939a4f3b5c8e28819fb2fb89daf262768a16d
---

# Common workflow patterns for AI agents—and when to use them

The article outlines three agent workflow patterns: sequential (for tasks with ordered dependencies), parallel (for independently executable subtasks), and evaluator-optimizer (for outputs refined iteratively against explicit criteria). The authors recommend testing a single agent first and adding orchestration complexity only when reliability, latency, or quality bottlenecks appear. Parallel tasks need a pre-designed result aggregation approach, while iterative workflows require quality thresholds, maximum iterations, and failure handling.

## Practical use

Provides directly usable selection criteria for architecture discussions, helping teams choose workflows based on task dependencies, cost, latency, and measurable quality gains.

## Evidence and limitations

This is a design guide based on the team's practice, without unified controlled experiments or quantified benefits. The value of parallel and multi-round evaluation depends on task independence, aggregation strategy, and evaluation criteria.

[Source](https://claude.com/resources/articles/common-workflow-patterns-for-ai-agents-and-when-to-use-them)
