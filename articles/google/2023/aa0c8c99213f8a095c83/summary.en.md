---
article_id: aa0c8c99213f8a095c83
source_content_hash: e64d90486b8e4e7d84b5e6da844235feb37355dcece79ed31df65784e9b2a03e
source_summary_hash: c1a67a32f8835d3f2e881359f093bf3b00ddad312749968ea3fd56cab14f03e6
generated_at: '2026-11-16T12:41:52+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Google Calendar will redirect bookers to Stripe, does not process or
  store any payment info
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:53+00:00'
  input_hash: aef0dc2d34407bbbb74f4c394844840eb3e1e17ff2e56d82a92562bd4b31db0c
---

# Google Calendar adds paid appointment bookings

Google Calendar integrates paid bookings into appointment schedules. Providers can connect Stripe and set a price, while bookers choose a time on the booking page and enter card information. Calendar redirects users to Stripe, does not process or store payment information, and charges no platform fee; providers and bookers handle cancellations and refunds through the Stripe dashboard. The feature covers several Workspace editions and Workspace Individual, with edition-specific administrator defaults.

## Practical use

Users offering consultations, classes, or other appointments can collect payment upfront, use Stripe for payment processing, and manage scheduling and payment settings in Calendar.

## Evidence and limitations

Google does not process or store card information and cannot assist with payment or refund issues; cancellations and refunds must be handled in Stripe. Business Standard has the feature enabled by default, while other editions generally require administrator enablement, with a phased rollout by domain.

[Source](https://workspaceupdates.googleblog.com/2023/07/paid-appointment-bookings-in-google-calendar.html)
