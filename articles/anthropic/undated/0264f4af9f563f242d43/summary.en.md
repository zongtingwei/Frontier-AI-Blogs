---
article_id: 0264f4af9f563f242d43
source_content_hash: c298cae90e56f01f80dbbc96227c919fc61df913890f6f917af5768141b74879
source_summary_hash: bebfd8b11d8b2b147c868d6e79a82669715efa38128ceeccfb84f7c25f226e25
generated_at: '2026-11-13T10:52:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Linear feature classifiers can be competitive, and sometimes even outperform,
  those based on raw-activations.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 29194e451e0a2f40f100360fe362e069a80f5fbb7832592ec16297ef7e46f760
---

# Using Dictionary Learning Features as Classifiers

Using harmfulness classification of bioweapons-related prompts as a test case, the article compares dictionary learning feature classifiers with classifiers on raw activations, finding features perform comparably or better on some synthetic and cross-lingual or encoded data, but no consistent advantage on human expert data. Feature interpretability helped identify a spurious correlation between academic writing format and the benign label, showing both classifier types are susceptible to it; training label format, domain data proportion, and context pooling all affect results.

## Practical use

A useful research reference for interpretable classifiers and dataset auditing: use features to locate spurious correlations while keeping raw activations as a strong baseline, and evaluate out-of-distribution and expert-constructed data separately.

## Evidence and limitations

The authors explicitly position this as preliminary experiments; it relies mainly on synthetic data with a small human dataset, and benefits vary with model and aggregation method. Interpretability does not guarantee robustness and no real-world bioweapon risk mitigation is demonstrated.

[Source](https://transformer-circuits.pub/2024/features-as-classifiers/index.html)
