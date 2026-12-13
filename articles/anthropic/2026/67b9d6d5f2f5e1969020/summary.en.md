---
article_id: 67b9d6d5f2f5e1969020
source_content_hash: cc4bca53e2bfc0a0bb1cc6cc6d18fec678213f3eeac60dac1b9bad8fde94a41c
source_summary_hash: b107147527fdac60fffbe126f45340275d3b3945b273a745a6cfd60226d8b7c3
generated_at: '2026-12-13T12:40:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it understands its mistake before I point it out at 2 a.m. or 3 a.m.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:11+00:00'
  input_hash: 2e8be821b7e6b912cc2d0effd781997f5bb38859586f900a67ab02e4b5b1c891
---

# Working at the frontier: How Rakuten builds agents overnight with Claude Fable 5

Rakuten AI business general manager Yusuke Kajitani has tested Claude models since September 2024 and used Claude Code to speed software development since March 2025; within a week his team deployed Claude Managed Agents across product, sales, marketing, and finance, connected to Slack, Microsoft Teams, and internal task systems. The team reports Claude Fable 5 can self-check assumptions during runs, return to original goals to correct course, and match the team's judgment style (taste alignment), enabling agents to handle multi-hour or overnight tasks unsupervised, with issue-resolution speed reportedly about 10x faster across departments. They also weigh cost, assigning tasks to Fable 5 versus smaller models based on per-task cost and completion rate.

## Practical use

Shows how an enterprise evaluates long-running agents: importance of self-verification, shifting delegation from tasks to decisions, memory mechanisms to avoid repeated mistakes, and a cost-efficiency strategy for routing work by per-task cost.

## Evidence and limitations

This is an Anthropic-published customer case; figures like the 10x speedup and one-week deployment are company-reported and independently unverified. The experience reflects individual testing, not a general model evaluation, and availability of Claude Fable 5 and related products depends on official releases.

[Source](https://claude.com/resources/articles/working-at-the-frontier-rakuten)
