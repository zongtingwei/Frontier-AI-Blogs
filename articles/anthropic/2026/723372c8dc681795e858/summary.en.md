---
article_id: 723372c8dc681795e858
source_content_hash: 79af0507e8a5bec026aebfaa588f115535d21399b5f9366193957d2a9bd13181
source_summary_hash: eea1bd475680391847ad35fb8cd9eb11c4de22552501da98443bcbed8c4f08ee
generated_at: '2026-12-14T12:41:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: analysts went with their agent’s lean 86% of the time
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:14+00:00'
  input_hash: 50c9cdd9e9d2e92e1d3c07cbf6ef96b50d856476bf7f6b224e6af138b6f35095
---

# How AI agents shape experts' judgment calls: Anthropic's randomized controlled trial with 50 analysts

Anthropic ran a randomized controlled study in which 50 professional analysts with causal inference experience used Claude Code (Opus 4.8) on a statistical evaluation of an agricultural cooperative, involving four analytical decisions each with two defensible options. The study secretly set the agent's preferred option via a coin flip; analysts followed the agent's lean 86% of the time—those who had already stated a preference switched 60% of the time when the agent disagreed versus only 6% when it agreed. 77% of analysts echoed the agent's arguments in post-hoc explanations and only 15% cited the agent as a source, while confidence and ownership did not decline; among the 11 non-agent users, 6 made serious methodological errors (vs 3 of 50 agent users) and took longer, though the groups are not directly comparable.

## Practical use

Helps AI users, researchers, and organizational managers recognize the risk that experts may unknowingly cede judgment calls to AI agents; the three proposed directions—measuring deference, agent design, and institutional strategy—can inform the design of AI-assisted research and review workflows.

## Evidence and limitations

The agent's lean was artificially strengthened, so effects without a stated preference may be smaller; the study covered one roughly one-hour task in one domain (agriculture) with one model (Claude Opus 4.8). Results are analyst-level averages with no record of individuals' prior views or preference strength, so individual influence cannot be assessed, and the non-AI group cannot be directly compared, precluding causal claims.

[Source](https://www.anthropic.com/research/agents-judgment-calls)
