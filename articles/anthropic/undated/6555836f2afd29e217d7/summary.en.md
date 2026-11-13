---
article_id: 6555836f2afd29e217d7
source_content_hash: 7a3ebb88327cf0470911e2e8b421f0e1b42305e32c5875c659fe8ad7657bd970
source_summary_hash: 61c0f86c74da90f743399bb727d6dd1c851c8fc6d2b3266c48bb3a377b1b4fbc
generated_at: '2026-11-13T10:51:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The base64 feature has overlap between its "real weights" and "interference
  weights".
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 453af88126f025e2a6914f75191172057841b8e4d3f8d26e158d81ea71818d4a
---

# A Toy Model of Interference Weights

This preliminary study uses a toy model to explore interference weights arising from superposed weights, showing that even with the correct features found, effective connections between features can contain components that don't improve loss. The authors compare definitions—deviation from ideal relative weights, single-weight ablation loss contribution—and test cheap heuristics like magnitude, attribution, and firing frequency; experiments also show real and interference weights can overlap, so simply deleting small weights is insufficient.

## Practical use

Provides a problem framework for moving from single-sample attribution maps to global circuit analysis, with toy models, ablation definitions, and heuristic filtering methods to inform follow-up research.

## Evidence and limitations

The authors explicitly request low-confidence interpretation: evidence comes mainly from toy models, some not trained to convergence; definitions are not equivalent, exact computation over full models doesn't scale, and whether interference weights are negligible for alignment remains a hypothesis.

[Source](https://transformer-circuits.pub/2025/interference-weights/index.html)
