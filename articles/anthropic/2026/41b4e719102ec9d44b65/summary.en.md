---
article_id: 41b4e719102ec9d44b65
source_content_hash: 958b708921a26ab1bcf7f26dafc59ad475c7995009cf4be937429f9aeb45c020
source_summary_hash: bdc8a6864430724488131a0326739b058d70b3dcae028b9accf412750fff74a9
generated_at: '2026-12-04T12:16:16+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Calls to `claude-sonnet-4-5-20250929` or `claude-sonnet-4-5` return
  an error
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:16+00:00'
  input_hash: b78b65fce32475dd6efe97ddd4db9a35815eb5f79f04a7698f76fa2a690c2e1f
---

# Claude Sonnet 4.5 Has Been Retired on the Claude API

The blog states that Claude Sonnet 4.5 has been retired on the Claude API. Calls to `claude-sonnet-4-5-20250929` or `claude-sonnet-4-5` return an error, so any app still using either ID stops working until the model is changed. The recommendation at the time was Claude Sonnet 5.5: change requests to `claude-sonnet-5-5` and follow the migration guide for the other required changes.

## Practical use

It helps API users identify the retired model IDs and gives a replacement model and migration path to prevent continued application errors.

## Evidence and limitations

Amazon Bedrock and Claude Models on Google Cloud managed by Google set their own schedules, so dates on those platforms can differ.

[Source](https://claude.com/changelog/claude-sonnet-4-5-retired)
