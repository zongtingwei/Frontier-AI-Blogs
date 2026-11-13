---
article_id: 4a0e0cde48f1cda8ea4d
source_content_hash: 3b599b4113ccddefb1e7e982ca6f8429dae656ea465c32da759ceb03393071b2
source_summary_hash: a228cc6c467677ea6705fab5c4197f6a9c39e58cb476ebf3c277d885182e0965
generated_at: '2026-11-13T10:49:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The overlapping nature of these bugs made diagnosis particularly challenging.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:17+00:00'
  input_hash: 82e8c78ac4a1a0ffafc4c74c3d14b4d0e30a811d17aba4ee9e7fcf050aa62338
---

# A postmortem of three recent issues

Anthropic's postmortem covers three infrastructure problems causing intermittent Claude quality degradation: misrouted context-server traffic, corrupted generated outputs, and a compilation error affecting approximate top-k on TPUs. The issues overlapped due to differing traffic distribution, batch sizes, and model configurations, and standard evaluations failed to catch user-reported problems in time. Fixes included routing repairs, config rollback, and switching to higher-precision exact top-k, with commitments to continuous production evaluation and better feedback debugging tools.

## Practical use

A fault case study for model-serving engineering on cross-hardware consistency, sampling numerical precision, and production-traffic validation, clarifying how infrastructure changes affect output quality.

## Evidence and limitations

This is a vendor-internal postmortem without full raw request data; the compilation issue's effect on Haiku 3.5 was confirmed, but its effect on some other models remained suspected, with Sonnet 4 not reproducible.

[Source](https://www.anthropic.com/research/a-postmortem-of-three-recent-issues)
