---
article_id: df8f12302a5b421ac186
source_content_hash: f389db0f7cbf6ff89d954a8d5899eb45c8799ecd9a6b1d1f067dd224aa5854a9
source_summary_hash: 1664968286f15db380654c4b57656a4a7a058dceb978981d1a6669b7730d2f9c
generated_at: '2026-12-17T05:41:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: identify patterns across related interactions without giving OpenAI
  personnel access to the underlying content
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:31+00:00'
  input_hash: e4086e4d456a93af710a3b01c677b6fdacf00deb947d5a6e40cdc063914cae84
---

# Offering Zero Data Retention for frontier models

OpenAI describes Zero Data Retention for eligible API customers: prompts and responses are not retained after processing, customer content is not exposed to OpenAI staff for review, and enterprise data is not used for training without explicit consent. Because severe risks may only emerge across multiple interactions, OpenAI is previewing Private Safety Processing, an automated system that identifies patterns across related interactions and returns narrowly defined safety signals without OpenAI personnel accessing the underlying content. In ZDR deployments content stays on customer-controlled infrastructure, or is encrypted with customer-controlled keys when OpenAI provides storage; a September 22, 2026 update announced phased rollout to API customers.

## Practical use

Helps evaluate deployment options combining ZDR with cross-interaction safety monitoring: customers can learn how risk signals are generated and adjudicated for law enforcement, how to investigate alerts and appeal themselves, and what safety exceptions apply.

## Evidence and limitations

This is an official preview and planned update; Private Safety Processing was only being tested with early customers and rolling out in phases, with no technical white paper published alongside. Statutory exceptions exist: suspected CSAM images are retained even in ZDR deployments for human review and reporting.

[Source](https://openai.com/index/offering-zero-data-retention-for-frontier-models)
