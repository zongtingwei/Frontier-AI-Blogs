---
article_id: 13225fd2d35747347372
source_content_hash: 6ef4e1d1a731cc523d18052def9674ff41536822969fe3b571449f7c8b0eb48d
source_summary_hash: 2feaed8056503610ca29eaaa3dc8902f4a13dbfbde9a81f4f0d583095a26a742
generated_at: '2026-12-13T12:40:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: saw a roughly 2x faster runtime with the latter
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:48+00:00'
  input_hash: 97e3ac063b8a7b870a6ed1cebbd4eedfb92477e80d2002b79300a8a31a20f3d0
---

# Building agents: When to fold subagents into your main agent loop

This blog shares an architecture lesson from the Claude Platform: in most enterprise deployments, a single agent loop with progressive disclosure of skills and tools (showing short descriptions first, loading full content on demand) often outperforms an orchestrator-subagent design, with lower cost and latency. It lists three cases where subagents should be kept (context bloat degrading performance, parallel task processing, and conflicting instructions), and proposes a phased migration approach: build an end-to-end evaluation set first, convert subagents into MCP tools and skills, then compare evaluations one by one.

## Practical use

It can be used to assess simplification directions for enterprise multi-agent systems: first establish an evaluation baseline, then merge domain subagents by coupling level, turn prompts into skills, convert API calls into tools, and have a small central team maintain the system prompt and end-to-end quality. The blog's migration kit and /claude-api skills series (build-eval, prompt-audit, hillclimb, cost-optimize) can assist with running evaluations and optimization.

## Evidence and limitations

The conclusions are based on comparisons and self-reported data from Anthropic's Applied AI team across several enterprise deployments (e.g., one customer measured a roughly 2x faster runtime with the single-loop approach compared to a multi-agent framework); these are empirical recommendations rather than systematic experimental findings. Effectiveness depends on model capability and the specific scenario, and the blog itself stresses that architecture decisions should be made after measuring each case individually.

[Source](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)
