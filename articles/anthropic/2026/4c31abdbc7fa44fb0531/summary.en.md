---
article_id: 4c31abdbc7fa44fb0531
source_content_hash: bee1075041a317b23cd4f20a325e6651e3a63e57329e524bc0cdaa033e0600af
source_summary_hash: 845f6274f1f0de318e50081123523130d53405473a754544d6a8d4ba771c31dc
generated_at: '2026-11-13T10:49:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: You can also configure routines to be triggered by API calls.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:08+00:00'
  input_hash: a0a39c9ab13abd337379c7c060884a957f9a0ee19877f3cea3c5ae17269b45b5
---

# Introducing routines in Claude Code

The article introduces routines, launched at the time as a research preview: prompts, repositories, and connector configurations packaged as repeatable cloud automations triggered by schedules, API requests, or GitHub events, without keeping a local machine on. GitHub routines create sessions for PRs matching filters and keep receiving comments and CI updates; cited uses include triage, documentation sync, deployment checks, and custom code review, with runs consuming subscription quota and subject to daily limits.

## Practical use

Helps teams map recurring development work to scheduled, API, or repository-event-triggered flows, and to account for quota and session organization before designing automations.

## Evidence and limitations

The listed workflows are application patterns, not evidence of fix success rates or deployment safety; webhooks started with GitHub at the time, and while the text lists Ultra availability, it does not specify its daily run limit.

[Source](https://claude.com/resources/articles/introducing-routines-in-claude-code)
