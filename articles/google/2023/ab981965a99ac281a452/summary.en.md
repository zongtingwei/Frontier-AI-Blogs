---
article_id: ab981965a99ac281a452
source_content_hash: f607b5efa2775cf0d955c0d3b545005ebcece28bc762c5999616fade5373019c
source_summary_hash: d90d4e73ad843d25a5cc47cf99a625cfa85e1f39f791d5d2efe7b48eb5125487
generated_at: '2026-11-16T11:05:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: categorised 89% of all 71 million possible missense variants as either
  likely pathogenic or likely benign
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:50+00:00'
  input_hash: 2259560eed084bffba235a2da0e330a4cce265fa62fa15f8c27a685493f225b5
---

# AlphaMissense classifies 71 million missense mutations

The blog introduces AlphaMissense, a DeepMind AI tool fine-tuned from AlphaFold, which scores all 71 million possible missense variants in human proteins and classified 89% as likely benign (57%) or likely pathogenic (32%), whereas only about 0.1% had previously been confirmed by experts. Model code and all predictions are openly available, integrated with Ensembl VEP via EMBL-EBI, and an evaluation with Genomics England confirmed accuracy.

## Practical use

Researchers can use the free catalogue (including predictions for 216 million single amino acid substitutions across 19,000+ human proteins and per-gene averages) to pre-screen variants, prioritize wet-lab resources, and gauge genes' evolutionary constraint via gene-level scores.

## Evidence and limitations

The blog states predictions are not designed for direct clinical use and should be interpreted with other evidence; the classification threshold yielded about 90% precision on a known-disease database, and the model does not predict mutation-induced structural changes or effects on protein stability.

[Source](https://deepmind.google/blog/a-catalogue-of-genetic-mutations-to-help-pinpoint-the-cause-of-diseases)
