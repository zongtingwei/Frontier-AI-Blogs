---
article_id: 0884ea8c1012f53ac711
source_content_hash: a0327edbc0d6acd0515c66b57b20bd34e06a6737aa495934017731c9ce094673
source_summary_hash: 98c41d9de849704b452a99ce61498198c363208f51d05e20e7d7f87c7adaea51
generated_at: '2026-12-13T12:40:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: answered more than 75% of questions people posted
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:08+00:00'
  input_hash: f0512ef20e20ea3bde5658d867414f3d844173ac95abe626b4975cc6222f601d
---

# Self-service data analytics in Slack: how Anthropic deploys Claude Tag for ad-hoc questions

Anthropic's data team, building on a foundation of a semantic layer, skill files, and an evaluation suite that achieved roughly 95% accuracy, deployed Claude Tag in Slack to offer company-wide self-service data analytics. Core practices include treating skill files as continuously refreshed service content re-read in each conversation; adding analytical skills beyond data knowledge covering forecasting, retention, funnels, charting, and writing; integrating an internal knowledge index to explain why metrics moved; restricting the service account to governed data with column-level PII masking; and logging structured telemetry for every question to track adoption and correctness. The post reports that Claude Tag answered more than 75% of questions posted in one data channel within a month, typically responding within one to two minutes.

## Practical use

Provides a reusable deployment sequence and checklist for analytics agents in enterprise Slack: set permissions first, then distribution, add telemetry on day one, connect the knowledge index, and finally add analytical skills. It also offers concrete risk controls such as skill refreshing, column-level PII controls, and treating channel membership as access authorization.

## Evidence and limitations

The data comes from Anthropic's internal environment, which already has a governed semantic layer, an internal knowledge index, and established permission systems. The self-reported 95% accuracy and 75% answer rate are not independently verified, and transferability to other organizations is not demonstrated in the post.

[Source](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions)
