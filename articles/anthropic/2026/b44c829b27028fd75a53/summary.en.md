---
article_id: b44c829b27028fd75a53
source_content_hash: 9791b1af92959b97202a4f7fbdc83d202a60897df3f7405b083c9dd9ae2a6bed
source_summary_hash: ced4c904daacbfca1f16e15df1228fa0c0aeec38ab1bd05583af8f1b4274a22c
generated_at: '2026-12-14T12:41:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: On average, Claude was able to speed up such tasks roughly 4x while
  sacrificing a minimal amount of precision
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:16+00:00'
  input_hash: d6902d223425022d49d58439f3fa09dce1411b7e2010a378dd0123b8886bb504
---

# How Claude is uplifting biomolecular modeling

Anthropic had a general research model optimize more than 30 open-source deep learning models for protein structure prediction, protein design, protein language models, and genomics: average speedups of about 4x with minimal precision loss, and bit-identical outputs at roughly 2x speedup. Its in-house FlashPairformer kernel for triangle attention averages 2.7–2.9x faster than NVIDIA cuEquivariance. A new low-memory 'Big' mode enables inference on systems with over 70,000 tokens on a single GPU node, successfully folding large molecular machines such as human mitochondrial complex I, TRiC, the proteasome, and bacterial ribosome. Combining these optimizations, three Claude models matched the in silico ipSAE binding scores of the earlier Mythos 5.1 campaign (which used ~100x more GPU time) on 16 targets using a single H200 and about $150 in GPU plus token costs; the optimized code is open-sourced.

## Practical use

Readers get open-source accelerated implementations of 30+ biomolecular models and the FlashPairformer kernel to cut compute costs for protein structure prediction and design, plus information on a protein design competition run with Adaptyv Bio that includes wet-lab validation and Claude and Modal compute rewards.

## Evidence and limitations

All speedup and design-quality figures are Anthropic-reported in silico (computational) results; while ipSAE scores are reportedly correlated with wet-lab binding, the blog reports no wet-lab validation of binder function, and structure-prediction results do not imply clinical efficacy in drug discovery. Predictions for very large systems (over 31,000 tokens) are not correct.

[Source](https://www.anthropic.com/research/claude-uplifts-biomolecular-modeling)
