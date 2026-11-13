---
article_id: 7f82d995c515e5ba429e
source_content_hash: d661e3ab6c99fa4cd4d2a56db39e02e246892d9525357f70153fa0a5ae3a0edb
source_summary_hash: 61dd25f4d65b8f5043d420ee316c5bdbabcfb5146f77c3edc6659133a02781ea
generated_at: '2026-11-13T10:46:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Fyxer converts those comparisons into training data using Direct Preference
  Optimization (DPO).
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:09+00:00'
  input_hash: a46a64c5e4d86fec35fdafbb496725ee664acff514b2d9064dcd8870c526877f
---

# How Fyxer built an AI executive assistant people trust

The article describes how Fyxer combined experience from over 500,000 hours of executive assistant workflows with OpenAI models, using 30-50 specialized models to split email classification, intent detection, memory retrieval, and reply generation. The team applied supervised fine-tuning and LoRA for tasks, converted user edits of drafts before and after into DPO preference data, and used A/B testing for release decisions. The company reports 53% of drafts were accepted without edits at the time, and over 90% of users still paid and used the product daily on day 90.

## Practical use

A useful reference for products heavily dependent on personal tone and relationship context: iterate by combining real business data, narrow-task models, selective memory, and user edit feedback.

## Evidence and limitations

Acceptance rates, retention, and model advantages are company-reported and from internal evaluations without disclosed sample sizes or test designs; acceptance without edits does not mean content is objectively correct, and broader autonomous coordination remains a development goal.

[Source](https://openai.com/index/fyxer)
