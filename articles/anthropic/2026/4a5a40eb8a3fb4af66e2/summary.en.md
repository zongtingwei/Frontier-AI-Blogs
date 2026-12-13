---
article_id: 4a5a40eb8a3fb4af66e2
source_content_hash: 611e99d10f9eef80dd6829a55f74d194b796e39eeba5634a7c886d9d37d1b4ab
source_summary_hash: 379cb58c4c65dad3679709f379c3d167b3f30c284aa6e258229340a2184656f5
generated_at: '2026-12-13T12:41:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'in production, three workflow patterns come up often: sequential,
  parallel, and evaluator-optimizer.'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:55+00:00'
  input_hash: 34b1c091e5c0e6e25f8aca5b370d8a2e56ea1fa2a5e4e61b45ad45a0849a9de7
---

# Common agentic design patterns for AI agent workflows—and when to use them

The article describes three workflow patterns common in production: sequential workflows for multi-stage tasks with dependencies, trading latency for accuracy; parallel workflows that run independent subtasks concurrently and aggregate results, speeding completion at higher cost; and evaluator-optimizer workflows, where generation and evaluation agents iterate to improve output quality at the cost of extra tokens and time. It also briefly covers routing and orchestrator-workers patterns, and recommends starting with a single agent, then introducing more complex patterns based on task structure, latency, and cost constraints; patterns can be nested and combined.

## Practical use

Provides a selection reference for building production LLM agent systems: choose patterns based on whether tasks have dependencies, can be parallelized, or need iterative quality refinement, with practical advice on applicable scenarios, trade-offs, and stopping conditions for each pattern.

## Evidence and limitations

The content is experiential guidance from the Claude team based on work with dozens of teams—an engineering-practice reference rather than empirical research conclusions. Concrete effects (latency, cost, quality gains) must be measured in one's own context, as the article offers no quantitative data.

[Source](https://claude.com/resources/articles/common-workflow-patterns-for-ai-agents-and-when-to-use-them)
