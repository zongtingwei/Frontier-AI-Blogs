---
article_id: 8f3e5c5adcc7793b6456
source_content_hash: 608fac872b76829cddd2842d8cb12192dd3c9f1194bb2285bc1c6dd27b38c467
source_summary_hash: d63dfc0a0618b410c2c5b421e7766fe73d94f1f478fb30171e8a8ab3d3cc5cbe
generated_at: '2026-12-04T12:16:34+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The research preview is over for this model, so the
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:34+00:00'
  input_hash: e02bba98ebb3caebd5dafc423fbe8b232c17556c4de042e672555ea4d6fa7808
---

# Fast mode for Claude Opus 5.5 leaves research preview

The blog states that fast mode for Claude Opus 5.5 no longer required access requests or the fast-mode-2026-02-01 beta header, although continuing to send the header would not break anything. The Start, Build, and Scale usage tiers each receive a default fast mode rate limit, and Azure-hosted deployments can also use it through Claude in Microsoft Foundry. Claude Opus 5 and Opus 4.8 remain in research preview, so requests to those models must retain the beta header.

## Practical use

Opus 5.5 users can remove preview access and header requirements and adjust deployments while distinguishing models that still require the legacy header.

## Evidence and limitations

No tier-specific rate-limit values or latency improvements are provided. Leaving preview applies only to Opus 5.5, not Opus 5 or Opus 4.8.

[Source](https://claude.com/changelog/fast-mode-opus-5-5-leaves-research-preview)
