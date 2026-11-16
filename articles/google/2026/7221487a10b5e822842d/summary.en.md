---
article_id: 7221487a10b5e822842d
source_content_hash: f3a92de1020fb4f8b0d5f0555cb40ad74653a79601032f5e244d6e58cebb5071
source_summary_hash: a0f12badeefef7b3afa24362cfb4780c9f5df82644485d5ce9bf4ac4d7fa645d
generated_at: '2026-11-16T11:22:17+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: 'The process is simple: top up your account with credits'
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:18+00:00'
  input_hash: ed67cbc2b07d99d3c97ab1ffda0552dbcc54587d84153868021fb58fbf32dc88
---

# Gemini API Prepay Billing: Balance Management and Transition to Postpaid

The blog introduced prepaid billing for the Gemini API in Google AI Studio: developers could purchase credits, make API calls against the balance, optionally enable automatic reloading when the balance was low, and view spending and remaining credits in the billing interface. At the time, access initially covered new Google Cloud Billing Accounts in the US that enabled the Gemini API, with global rollout planned over the following weeks; after establishing a consistent payment history and reaching higher Usage Tiers, developers could move future usage to standard postpaid billing to consolidate Cloud bills and obtain higher rate limits.

## Practical use

This explains budget management for prototyping and the conditions for moving from prepaid credits to postpaid billing; budgeting for automatic reloading should account for its ongoing charging mechanism.

## Evidence and limitations

The availability scope and global rollout plans described at the time do not establish current availability. The source explicitly excluded Invoiced or Offline accounts and did not specify top-up amounts, prices, or tier-upgrade thresholds.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/prepay-gemini-api)
