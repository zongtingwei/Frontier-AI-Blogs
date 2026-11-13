---
article_id: 3f112375e9075e0c6270
source_content_hash: e2a82d0386528aa7fab3af36fa0827f18c523d2d023038743897b1b000374797
source_summary_hash: dbbe685f93f29232463357d683df024a4c5b86882552023ab7c2356df71fa1c4
generated_at: '2026-11-13T10:46:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: In preliminary testing with synthetic data, we achieved a 94.8% detection
  rate for nuclear weapons queries
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:21+00:00'
  input_hash: 759a538c4ce2d38f290f11789fa06c4d2ba1d1abd65ca3ccfacdf88061dfec56
---

# Developing nuclear safeguards for AI

Anthropic, working with the US National Nuclear Security Administration and DOE national laboratories, built classifiers using expert-provided risk indicators to distinguish nuclear-weapons-related risk conversations from normal nuclear energy, medical, and policy discussions. Officially reported figures from preliminary synthetic-data testing show a 94.8% detection rate, 96.2% overall accuracy, and no false positives. At the time the system was experimentally monitoring some Claude traffic; false positives still occurred on real conversations, and layered summaries providing cross-conversation context could correct some judgments.

## Practical use

A reference for safety monitoring in sensitive domains: jointly validate using shareable expert indicators and synthetic data, then refine judgments with cross-conversation context.

## Evidence and limitations

The quantitative figures come from preliminary synthetic testing and do not represent real-traffic performance. Deployed effectiveness is mainly illustrated by examples; detected risk content included internal red-teaming and does not mean real proliferation has been prevented.

[Source](https://www.anthropic.com/research/nuclear-safeguards-for-ai)
