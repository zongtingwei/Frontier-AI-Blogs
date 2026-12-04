---
article_id: 98c5cce3290b752fafb1
source_content_hash: 7675cfa66566e781eea743a058cf343028462bca68b15bba369316155b4ce13a
source_summary_hash: 496e2d3794f5939f877fbd3a5d984d8a8431aec5973322874a2052c5c0401971
generated_at: '2026-12-04T12:17:21+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: inference runs on US servers across every Claude app
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:21+00:00'
  input_hash: 5fa5338fe736d2f56a5db000d1f1d5838347081768b131d7e29f2da685620e4d
---

# Claude Enterprise Adds US-Only Inference

The changelog says US-only inference was then generally available, and Claude Enterprise organizations on usage-based plans could enable it themselves. With the setting on, inference ran on US servers across every Claude app, but the setting did not control data-storage or connector-processing locations and did not apply to the Claude API; usage on Claude Opus 4.6, Claude Sonnet 4.6, and later models was billed at 1.1 times standard API rates. It was off by default and could be enabled under Organization settings, Data and privacy, US-only inference.

## Practical use

This helps enterprises verify inference location, activation steps, and added cost while distinguishing inference routing from other data processing.

## Evidence and limitations

Availability was limited to eligible usage-based Enterprise organizations, and the setting excluded the Claude API, storage, and connector processing. Organizations with US-only contract terms or a previous global-routing opt-out needed to confirm settings and pricing with their account team before changes.

[Source](https://claude.com/changelog/us-only-inference-enterprise)
