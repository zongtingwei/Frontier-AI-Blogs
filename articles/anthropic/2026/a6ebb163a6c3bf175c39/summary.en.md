---
article_id: a6ebb163a6c3bf175c39
source_content_hash: 9e5b66134d55f957f298af1d27bca9dccc4ffe3e92b539c2b59df0b604971153
source_summary_hash: dac07ca0226906b19af61537e00c932cbf4797b00046052f7a0323d00e87baca
generated_at: '2026-11-16T06:35:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: On average, people make about 70% of the planning decisions but only
  20% of the execution decisions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:37:50+00:00'
  input_hash: 96a453398de62ba9bbb4aff1df8d31abeb8b92a8fff818eb07743c3a15e784a9
---

# Agentic coding and persistent returns to expertise

An official report analyzed about 400,000 Claude Code interaction sessions from roughly 235,000 users between October 2025 and April 2026, using a model to classify tasks, human-AI division of labor, and success rates. Users on average made about 70% of planning decisions but only 20% of execution decisions; higher domain knowledge scores corresponded to more actions per instruction, with verified success rates rising from 15% for novices to 28–33% for medium-and-above levels. Over the same period, the share of code-fixing sessions fell from 33% to 19%, while deployment/operations, data analysis, and documentation writing rose.

## Practical use

Its task classification, decision-attribution, and success-evidence framework can be used to evaluate agentic coding usage, with clear task rules, verification requests, and error correction as user training priorities.

## Evidence and limitations

This is an observational analysis where domain knowledge, occupation, and success are all model-inferred from sessions, so it cannot establish causality between expertise and success; within-session verification does not reflect real code adoption or economic returns. Non-interactive use was excluded, and task value was estimated from freelance quotes rather than actual income.

[Source](https://www.anthropic.com/research/claude-code-expertise)
