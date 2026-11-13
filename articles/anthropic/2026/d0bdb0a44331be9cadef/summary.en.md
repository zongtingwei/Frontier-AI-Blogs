---
article_id: d0bdb0a44331be9cadef
source_content_hash: 93be4c541354cb104e13c24a4410c23bafe78b14141206a2d764014280c70388
source_summary_hash: b27878dc9d54c0dcd4a94b04ec4afa7d88e9d54cdf30c1d68ff42bb61dd5f800
generated_at: '2026-11-13T10:47:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Not all tasks require complex loops; start with the simplest solution
  and use these patterns selectively.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:06+00:00'
  input_hash: bac0d8953c7a9c95cdad612771df1b2948cd15202427f07b9d054a9eb415fe60
---

# Loop engineering: Getting started with loops

The article defines an agent loop as repeatedly performing work until a stop condition is met, and introduces turn-based, goal-based, scheduled, and proactive loops by their triggering and termination methods. Drawing on Claude Code features of the time, it explains how to run ongoing tasks using verification skills, goal determination, scheduling, and workflow organization. Practical advice includes defining success criteria and iteration limits, arranging independent review, small trial runs, and scripting deterministic steps to balance code quality and token cost.

## Practical use

Serves as a reference for designing coding agent workflows, helping decide whether to delegate verification, stop judgment, time-based triggering, or entire repeated tasks to the system.

## Evidence and limitations

This is workflow guidance rather than a controlled experiment, with no quantified quality or cost benefits; some features were in research preview at the time, and automated loops still depend on verification criteria and environment configuration.

[Source](https://claude.com/resources/articles/getting-started-with-loops)
