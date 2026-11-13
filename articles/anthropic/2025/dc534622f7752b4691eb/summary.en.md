---
article_id: dc534622f7752b4691eb
source_content_hash: 34d507ec582430b25f806b9b2119a9c3d95fb4eadcb02faa154eba046efaace6
source_summary_hash: 30480e6ca9434e7c7c23ac93eec639272f190ac13aea00a29a574a0ca56b4d5a
generated_at: '2026-11-13T10:49:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We measured the impact of data filtering as the performance difference
  between the paired models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:12+00:00'
  input_hash: eb04f111aac38f59d436e9cd07a8a2b2889dc7be404e5acb0589f8632f8477af
---

# Enhancing Model Safety through Pretraining Data Filtering

Researchers used classifiers to identify and remove harmful CBRN information from pretraining corpora, then trained models from scratch on equal sample counts for paired comparisons. At a mid-scale model size, accuracy on harmful capability evaluations at a designated threshold fell from 33.7% to 30.8%—a relative drop of roughly 33% after subtracting a 25% random baseline—with no significant decline measured in nearby beneficial capabilities. In actual filtering, a small fine-tuned classifier outperformed a setup adding a prompt-based classifier review layer, showing that classification scores on synthetic data may not predict filtering performance on real corpora.

## Practical use

Offers a transferable experimental design for training data governance: controlling training sample size, evaluating adjacent benign scientific capabilities, and correcting harmful-capability changes against a random baseline.

## Evidence and limitations

The 33% is not a raw accuracy drop, let alone a real-world harm reduction; the evidence comes from model evaluations, and separating dual-use knowledge remains difficult. How much capability malicious fine-tuning or in-context prompting could recover is still an open question.

[Source](https://alignment.anthropic.com/2025/pretraining-data-filtering)
