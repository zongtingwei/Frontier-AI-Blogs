---
article_id: ea7cfd31aaf21dbe86ca
source_content_hash: 7d271284dceaffb5cf1f5e2c3eaf74dceec6aa50e91a39b693575f5ca73ef6dc
source_summary_hash: 40dd31d3d4e9df5f075714b4fb2b52d22344151b3db52b3d2a8c0797d9fa0ba4
generated_at: '2026-11-13T10:53:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our Research system uses a multi-agent architecture with an orchestrator-worker
  pattern, where a lead agent coordinates
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:59+00:00'
  input_hash: 501ffc0e971b01531618f62a06a11e3e9c0157a7620a16bae50ff0c887da7064
---

# How we built our multi-agent research system

The article describes the multi-agent architecture behind Claude Research's move from prototype to production: a lead agent decomposes questions, parallel subagents search and compress information, and results are synthesized with citations. Anthropic reports a 90.2% improvement over single-agent performance on internal research evaluations, but multi-agent token consumption is about 15x that of normal chat. It also shares engineering lessons on task delegation, tool design, result evaluation, checkpoint recovery, and deployment coordination, stressing fit for high-value, parallelizable information research.

## Practical use

An actionable reference for building research agents, including clear subtask boundaries, budget allocation by complexity, combining automatic and human evaluation, and saving intermediate state to resume long tasks.

## Evidence and limitations

The performance gain comes from Anthropic's internal evaluation and is not a universal gain across all tasks. High token cost, synchronous waiting, and coordination requirements limit applicability to tasks with strong dependencies and shared context.

[Source](https://www.anthropic.com/research/multi-agent-research-system)
