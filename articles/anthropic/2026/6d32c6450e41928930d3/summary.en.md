---
article_id: 6d32c6450e41928930d3
source_content_hash: b368b2ad310fd05c9c0436fa4bd9404d255a93d49953d83987f1a6aceb078046
source_summary_hash: bdb90ccb7f27373750f699de518b3fa0229a8d8377b46c444e6a48f4b174700e
generated_at: '2026-11-16T06:35:08+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: A higher price per token doesn't always mean a higher cost per task,
  or a better result.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:38:08+00:00'
  input_hash: 1c986d5f1dc748f25739c650e1e6325060a7541a253be9b1e3a9473761dbaadc
---

# Choosing Claude models: Combining Fable, Opus, Sonnet, and Haiku

The blog recommends starting most coding and knowledge tasks with Opus 5.5 at medium effort, choosing Sonnet 5.5 for clearly scoped tasks and Haiku 5.5 for simple, high-volume tasks, and evaluating Fable 5.2 for difficult technical projects. It emphasizes adding automated verification before adjusting effort or upgrading models, and accounting for caching, context, and division of work among subagents when calculating cost per completed task. According to official results on FrontierCode 2.0, Fable 5.2 at high effort scores similarly to Opus 5.5 at max effort, at roughly half the cost per task.

## Practical use

Use this guidance to design model routing and selection experiments: sample real tasks, define outcome checks, and compare completion costs across effort levels. Before switching models, check cache rebuilding, thinking-block compatibility, and API parameter restrictions.

## Evidence and limitations

Prices, model availability, and interface behavior reflect the blog's descriptions at publication, while cost and score figures come from specific official benchmarks or internal tests and cannot be directly generalized to real-world workloads. Advisor models and multi-agent combinations may not outperform a single model and require validation on your own tasks.

[Source](https://claude.dev/blog/which-claude-model-should-you-build-with)
