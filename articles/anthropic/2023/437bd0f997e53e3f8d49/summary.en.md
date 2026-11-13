---
article_id: 437bd0f997e53e3f8d49
source_content_hash: 90d1e55e9aa09b51e2cb3ab3f8044f75001283ea286bbbef077893d7ec159b5a
source_summary_hash: 5c4d31b4a1fe91d00faede820461f417baeb5798b7c00037714820b18861d6d8
generated_at: '2026-11-13T10:51:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the per-dimension normalizers in the Adam optimizer are to blame for
  the effect.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: ddfb2c186c4842f0adf7fb778767188277018b8f03ed4c429e851cda792deb72
---

# Privileged bases in the transformer residual stream

This piece discusses why coordinate directions in the transformer residual stream carry special significance in practice, even though theory suggests they should be no different from random directions. The research tentatively attributes this basis alignment to the per-dimension normalization in the Adam optimizer, and reports ruling out layer normalization and finite-precision floating-point computation as alternative sources.

## Practical use

Provides an optimizer-level reference hypothesis for studying residual stream representation and coordinate alignment, and highlights distinguishing architectural properties from training-process effects.

## Evidence and limitations

The input is only an abstract, without experimental setup or quantitative results; the attribution to Adam is explicitly stated as tentative.

[Source](https://www.anthropic.com/research/privileged-bases-in-the-transformer-residual-stream)
