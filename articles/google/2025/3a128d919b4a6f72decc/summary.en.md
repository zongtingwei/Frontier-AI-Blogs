---
article_id: 3a128d919b4a6f72decc
source_content_hash: a80944e3524e50b98cb5593c6fb3404a74846f1cbb769180b73e8578b97f9e1b
source_summary_hash: 9618ccc979ff783555a1c4a667e57e75bab4ddbcfeb3dd8c28c85959d4e81b48
generated_at: '2026-11-16T11:38:51+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Each User Pass grants unlimited access to an AppSheet app for the month
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:51+00:00'
  input_hash: 149db57040fa370d91a83d6f8287ff7a757221af7c053bae112301aff77c58d4
---

# AppSheet User Pass introduces pooled licensing consumed per user, app, and month

The blog introduced AppSheet User Pass: licenses were held in a shared pool and automatically consumed when eligible internal, external, or unauthenticated users accessed Core or Enterprise Plus apps, with each license allowing unlimited access to one app during the month. A user accessing multiple distinct apps in the same month would consume multiple licenses; the pool reset at calendar month-end, unused licenses did not roll over, and charges were based on the quantity committed for purchase. The announcement also stated that two Enterprise external-user license types would stop being sold on April 10, 2025, without service interruption for existing customers during the transition.

## Practical use

Supports estimating license demand from the number of distinct apps each user accesses per month and monitoring consumption through the Licenses page in the AppSheet Admin Console, helping plan internal and external application access.

## Evidence and limitations

Eligible users were those without an AppSheet license or with a lower-tier license than the app owner. User Pass did not independently grant app-building rights using Core or Enterprise features. The source provided no specific prices, and the arrangement should not be interpreted as payment solely for actual consumption.

[Source](https://workspaceupdates.googleblog.com/2025/03/appsheet-user-pass.html)
