---
article_id: b44c829b27028fd75a53
source_content_hash: 599e07caea7be86705aefc204fe44c8540f1508c39686885643ad5c37b3471b5
source_summary_hash: 14bf4d61fe13e054f068fac23595361fc3f188922e6aa64d30fb9e6fd36bbdee
generated_at: '2026-11-13T10:42:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: On average, Claude was able to speed up such tasks roughly 4x
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:21+00:00'
  input_hash: 562eb9c60b6ddab352187897386323b90e66c449430db9106bd53b947efd3299
---

# How Claude is uplifting biomolecular modeling

The article reports that an internal general research model, under human supervision, optimized more than 30 biomolecular models, achieving roughly a 4x average speedup with slight precision loss through FlashPairformer kernels and model-specific changes, and close to 2x when outputs were identical. A low-memory mode supported accurate modeling of some complexes over 10,000 tokens and inference on systems over 70,000 tokens on a single node. In binder protein design across 16 targets, a simplified workflow reached ipSAE computational scores similar to prior approaches using about 1% of the GPU hours.

## Practical use

Provides open-source references for optimizing inference in structure prediction, protein design, and genome models, and shows how combining kernel optimization, caching, and memory management can lower research compute costs.

## Evidence and limitations

Very large systems of over 30,000 to 70,000 tokens completed inference but their structure predictions were incorrect, and the binder protein results are computational scores that cannot be equated with wet-lab binding or clinical efficacy. Validation of the more than 5,000 designs in the competition remains a follow-up plan.

[Source](https://www.anthropic.com/research/claude-uplifts-biomolecular-modeling)
