---
article_id: 0b8dc2473cab870ca249
source_content_hash: 3c04110594a2b4b3ab977a5ab5d08671e67b408e5be7141443d00dc7bde2f5e6
source_summary_hash: fa90318110a0c3cc909e034bef276249527c68050866abcfff72fbca5765c434
generated_at: '2026-11-13T10:42:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'each GeneBench-Pro problem is built synthetically: we know the full
  causal structure'
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:03+00:00'
  input_hash: 12e8cab091ed1f1ce4c25492abef407e762e750be89ee268a7163ef08c91ffaa
---

# Introducing GeneBench-Pro

The article introduces GeneBench-Pro, a benchmark of 129 synthetic data problems across 10 domains that evaluates whether agents can diagnose flawed data, revise hypotheses, and choose analysis paths in computational biology. Problems are deterministically scored against known data-generating processes; 82 were sent for external expert review and 10 are public. The authors report that GPT-5.6 Sol passed 28.7% of problems at the highest reasoning tier and 31.5% in Pro mode, indicating that despite progress, models still struggle to reliably carry the full pipeline from exploration to final inference.

## Practical use

Useful as a reference for its synthetic data construction, error-analysis ablations, and expert-review design when building evaluations that separate code-execution ability from scientific judgment, and for locating weaknesses in data-quality diagnosis.

## Evidence and limitations

Performance on synthetic problems cannot be directly extrapolated to real research, wet-lab work, or clinical decisions. Human time figures come from expert estimates rather than measured efficiency trials, the possibility of year-end saturation is a prediction, and current pass rates do not support replacing experts.

[Source](https://openai.com/index/introducing-genebench-pro)
