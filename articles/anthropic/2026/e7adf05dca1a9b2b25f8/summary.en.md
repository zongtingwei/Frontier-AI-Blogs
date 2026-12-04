---
article_id: e7adf05dca1a9b2b25f8
source_content_hash: 1c2ee1adc905b6a52e5008a806590d4d8e72f49243356a6da64977704590ffc1
source_summary_hash: 3e9780fd27eb0a3a6f2b69edfafa17c1d8e911ed912a525a2786e7f816cc9d34
generated_at: '2026-12-04T12:15:43+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Every request counts against both the member's own limit and the pool
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:44+00:00'
  input_hash: 99064a8cf24977a399af94c1c2f632f28898a02c19048022cc8b3f2c519cc4d4
---

# Teams Can Share One Monthly Pooled Budget

The blog introduced pooled budgets, which gave a group one shared monthly amount so heavy Claude users were less likely to hit individual limits early while others left budget unspent. Every request counted against both the member's own limit and the pool. A member stopped when their own limit ran out or when every pooled budget available to them was exhausted, and could request more from inside Claude, sending the request to admins. Setup suggested an amount based on recent group usage, and admins with billing permissions received email alerts at 50%, 75%, 95%, and 100% of a budget.

## Practical use

Admins can combine individual limits with a shared pool to manage monthly team spending, use recent usage to guide the initial amount, and track consumption through threshold alerts.

## Evidence and limitations

Pooled budgets were available on usage-based Enterprise plans and on Standard or Premium seat plans with usage credits enabled. On the seat plans, they applied only to usage credits.

[Source](https://claude.com/changelog/pooled-budgets)
