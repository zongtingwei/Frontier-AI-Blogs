---
article_id: f9ff221789e0942ded4a
source_content_hash: 4ee33fd23505c9e165dc2d19dd0146e65626d292efaa693c87c1c8359e733d69
source_summary_hash: 03ddde04903dad2dc0e044f3430b7c623276c7c13e44a383de7a5095c6ca3e6a
generated_at: '2026-11-13T10:48:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: For every open task, guarantee that an agent is running in its own
  workspace.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:58+00:00'
  input_hash: d9fa1b6c4488a54e115fc4b28ed708984d4c231b306bbba0997fbedc8cc60323
---

# An open-source spec for Codex orchestration: Symphony

Symphony turns a Linear task board into a dispatch hub for coding agents: each task gets its own workspace, agents run continuously with restart on failure, work advances according to dependencies, and humans review the results. The team encoded orchestration requirements and development process into the spec, shipped an Elixir reference implementation, and manages sessions via the Codex App Server. The team claims some teams saw a 500% increase in merged PRs in the first three weeks, while noting that vague or judgment-heavy tasks still require direct collaboration.

## Practical use

A reference for building ticket-based agent workflows, focusing on workspace isolation, task dependencies, continuous supervision, verification materials, and making implicit team processes explicit in a spec.

## Evidence and limitations

The 500% figure is a self-reported PR count change from some internal teams, not evidence of code quality or overall productivity gains, and there was no controlled study. Symphony is positioned as a minimal reference implementation that the team does not plan to maintain as a standalone product.

[Source](https://openai.com/index/open-source-codex-orchestration-symphony)
