---
article_id: c66171ea99d49f307956
source_content_hash: 297db23e415652ba9e71784b1feea7ced1246d1a683a6efcde2c4a7fa83c8a48
source_summary_hash: b819dc90c197476fb405ed012469a0ad7881f889f285ae88015220d53584aabf
generated_at: '2026-12-11T03:01:28+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Claude Duet doesn't have access to your full card
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:28+00:00'
  input_hash: b04f6afe961239f3e5d516b2fae42fc582f1fb4cd615e365179690d7d193b678
---

# Claude Duet Can Pay with Link

The blog announced that Claude Duet could pay with Link, Stripe's digital wallet, for purchases approved by the user. To start, users selected Plugins, then Payments, then Link. After a request such as ink for an office printer, Duet found the item and asked for purchase approval. Once the user approved the amount in the Link mobile app or at app.link.com, Duet paid with a one-time card limited to that amount. Duet did not have access to full card or bank account numbers.

## Practical use

It supported a purchase flow with user approval for each amount and a one-time card that constrained spending to the approved total.

## Evidence and limitations

At the time, Link in Claude Duet was in research preview on Pro, Max, and Ultra plans in the US and required a US payment method. Purchases still required explicit user approval.

[Source](https://claude.com/changelog/claude-duet-pays-with-link)
