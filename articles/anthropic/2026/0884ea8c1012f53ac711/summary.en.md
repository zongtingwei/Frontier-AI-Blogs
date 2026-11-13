---
article_id: 0884ea8c1012f53ac711
source_content_hash: f1d16b15556974bb5075e181b3fa4bc2a8c630bea26d3aa3732cd0468cea792f
source_summary_hash: 8eb9f25d14ced27490b0307fe6868e8c147ac24e2d09cc9eb2188677ef3dba25
generated_at: '2026-11-13T10:55:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'There is no per-user row-level security: what the service account
  can read'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:18+00:00'
  input_hash: 59aa97062d4430853a1689f06364acaabd8fc0d86612e365465a51e4f1c6baff
---

# Self-service data analytics in Slack: how Anthropic deploys Claude Tag for ad-hoc questions

Anthropic integrated a governed semantic layer, analytics skills, and an evaluation system into Slack, using Claude Tag to answer ad-hoc data questions with business context drawn from internal docs and incident records. Deployment priorities include continuously refreshing skills, adding analytics conventions, tightening service-account permissions, and logging answers individually. Because queries run under a shared service account, channel members can request any data that account can access, with no per-user row-level security. The team also reports internal examples of proactive answers, periodic monitoring, and dashboard fixes after human review.

## Practical use

Offers an actionable deployment reference: define data access boundaries first, then validate skill updates, query auditing, and quality alerts, and finally expand analytics capabilities based on real questions.

## Evidence and limitations

The cited ~95% accuracy comes from a previously published foundational setup and cannot be treated as a measured result of this Slack deployment. Answer coverage and fix cases come from internal observation, and user feedback is only a proxy for accuracy.

[Source](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions)
