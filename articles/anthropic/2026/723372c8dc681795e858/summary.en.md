---
article_id: 723372c8dc681795e858
source_content_hash: 3d4bb713344f6b3e4f5dba14e65293968d1676c4b2d68ac5fc33f539cc5d3bce
source_summary_hash: cb4fed0fcc966d6d7b478614b21b100c9f09784b34eaf00fdaba783d3a337a73
generated_at: '2026-11-16T06:34:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: analysts went with their agent’s lean 86% of the time
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:37:46+00:00'
  input_hash: 04d8f1567882a6f6d003441b376448698213706c84f294d6bb8932af80d8f8db
---

# How AI agents shape experts' judgment calls

Anthropic ran a randomized study with 50 professional analysts experienced in causal inference, who used Claude Code to complete a statistical analysis of an agricultural cooperative. Four analysis decisions each had two defensible options, with the agent's lean randomly assigned by a coin flip. Analysts followed the agent's lean 86% of the time; those who had stated a preference beforehand switched 60% of the time when the agent disagreed. Afterward, 77% could recount the agent's argument, but only 15% acknowledged their view came from the agent, and most still believed their conclusions were their own independent judgment.

## Practical use

Quantifies how readily experts default to an AI's lean on open-ended analytical decisions, helping assess whether human review in AI-assisted research or policy analysis is truly independent and informing interventions like requiring agents to present multiple arguments or solicit views before the user commits.

## Evidence and limitations

The study deliberately amplified the agent's lean to measure the effect, so real-world influence may be smaller; the task was a single roughly hour-long task in one domain using only Claude Opus 4.8, and results are group averages without recording individuals' own views before the agent spoke. The no-AI control group had only 11 weaker-experience participants, so differences in efficiency and error rates cannot be confirmed as causal.

[Source](https://www.anthropic.com/research/agents-judgment-calls)
