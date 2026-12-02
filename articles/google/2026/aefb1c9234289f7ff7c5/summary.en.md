---
article_id: aefb1c9234289f7ff7c5
source_content_hash: 5d3481a21ad9a13266bc98fd6bf3bc7167245e711bc7200441a4c66397791b1e
source_summary_hash: 7d51630bd4a545d9f19681196912ed1bed8605e22026255dcfcb108cc639421f
generated_at: '2026-12-02T01:36:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Trained on more than 564 million cell states, CellGemma predicts how
  cells react across four major types of biological interventions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-02T01:36:59+00:00'
  input_hash: b895a618a4d073cd8b015a0aafcec6f79444f22768d57f0e2edd56225ccff6da
---

# CellGemma: Predicting cell responses to help accelerate cancer research

Google DeepMind introduced CellGemma, an open-source foundation model built on the Gemma 4 E4B architecture and trained on over 564 million cell states to predict how cells respond to four types of interventions: chemical drugs, cytokines, CRISPR gene perturbations, and real therapeutics. The model assigns about 20,000 dedicated tokens per gene, represents cells as "cell sentences," and outputs only gene changes relative to average response; it is one-sixth the size of last year's 27B model and runs locally on a single workstation GPU. In collaboration with academic partners, it performed over a million virtual screens across nearly 20,000 genes and 15,000 drugs, and prioritized candidates validated in thyroid cancer cell lines increased GPNMB protein expression—pre-treatment plus GPNMB CAR T cell co-culture cleared tumor cells that CAR T alone could not.

## Practical use

Researchers can run large-scale virtual screens locally at low cost, using the model's drug and gene target priorities to guide wet-lab validation; model weights are released under Apache 2.0 on Hugging Face and other platforms.

## Evidence and limitations

Wet-lab validation is limited to a CAR T co-culture proof of concept in thyroid cancer cell lines, with no in vivo or clinical results. Predictions concern transcript-level gene activity; the blog claims it was the only model exceeding population average across 32 benchmark evaluations, but actual efficacy varies by cell type and context, so screening results are for reference only.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma)
