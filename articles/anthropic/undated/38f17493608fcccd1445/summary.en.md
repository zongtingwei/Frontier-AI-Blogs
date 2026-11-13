---
article_id: 38f17493608fcccd1445
source_content_hash: 398cdc2d2f5ddf295e45e96f5aba73d09e8222bc741dbfde2d1ca89084b71abf
source_summary_hash: dbf779513c2cc49b462653c70d01072596e3c8ce4bd34922dc574980488460cb
generated_at: '2026-11-13T10:52:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we have not studied the robustness of any of the classifiers in this
  paper to adaptive adversarial attacks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:12+00:00'
  input_hash: 1746aa58f5834d90596da765589cd956179c0145e3ed9e4c22300c8e3f3582fc
---

# Cost-Effective Constitutional Classifiers via Representation Re-use

The research reuses the main model's internal representations, using linear probes or retraining only the final layer to identify prompts seeking bioweapons information. On a fixed test set, the final-layer classifier performed close to an independent classifier with roughly a quarter of the main model's parameters, and EMA probes achieved competitive detection with very low added compute; used as the first-stage screen in a two-stage system, the approach could cut costs by more than tenfold under the paper's cost assumptions, with no clear performance loss.

## Practical use

Provides a low-cost architecture reference for safety monitoring, covering per-token EMA scoring, shared-backbone final-layer classifiers, and cascaded screening, and explains how to focus on detection in low-false-positive regimes.

## Evidence and limitations

The detectors were not tested against adaptive adversarial attacks, and results are mainly limited to bioweapon-related input classification. Costs are illustrative estimates based on architecture and input length assumptions; first-stage misses could bypass the stronger downstream classifier.

[Source](https://alignment.anthropic.com/2025/cheap-monitors)
