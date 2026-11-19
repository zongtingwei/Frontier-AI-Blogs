---
article_id: 9434292048106a1c3b9a
source_content_hash: c54d9cb45c72802eca4ec9159c0c97e427da6ab23e4a1b8e698f6f9c8623b325
source_summary_hash: 32bc82bc5536798f09986f45dbd00f3800b7faae5af0a1aa57e683bc00ee4e2e
generated_at: '2026-11-19T03:46:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: customers link their Claude Platform organization instead, and usage
  is billed directly to it
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:47:03+00:00'
  input_hash: 60bbaf436ee21e1a57340012b7fdc252759c97f6d22624d4dacf5bb920ef590c
---

# Linked Billing on the Claude Platform

Claude Platform launched a beta linked billing feature letting third-party platforms (such as coding agents and workflow automation tools) have end customers pay for their Claude API usage without sharing API keys, with usage billed directly to the customer's Claude Platform organization. Customers can approve platforms individually, set monthly spending caps, and unlink at any time, while platforms avoid hosting keys or building their own billing and can view per-customer usage in the Console or via the Usage and Cost Analytics API, choosing per request whether the platform or customer pays. Supported platforms at the time included Asana, Linear, Railway, Warp, and Ramp.

## Practical use

Helps platform operators and Claude Platform customers evaluate whether to adopt linked billing, covering the key-sharing-free security model, onboarding steps (create an app in the Console and integrate per documentation), and feature boundaries like spending caps and usage visibility.

## Evidence and limitations

The feature was in beta; requests run under the platform's organization, so customer-side settings such as IP allowlists, encryption keys, and data retention do not apply. Platform testimonials cited in the post are self-reported, not independent evaluations.

[Source](https://claude.com/resources/articles/linked-billing-on-claude-platform)
