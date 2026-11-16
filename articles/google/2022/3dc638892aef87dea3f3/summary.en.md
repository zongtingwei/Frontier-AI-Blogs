---
article_id: 3dc638892aef87dea3f3
source_content_hash: dee5cf0923edbecd055921ee09747525640e526c8d917e90dd5a48aff9259528
source_summary_hash: 9ae84edf0668d94e0acee1b7d83cc4a758aace4c5c659d91065716900097772c
generated_at: '2026-11-16T11:06:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a 4x smaller model trained on 4x more data would have been preferable
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:31+00:00'
  input_hash: 7455ab422a3d5384296d37e1933f10a8f058a64c39626f755a2073b375921848
---

# An Empirical Analysis of Compute-Optimal Large Language Model Training (Chinchilla)

This DeepMind blog post describes an empirical study that trains models of various sizes and token counts to estimate the optimal trade-off between model parameters and training data for a given compute budget. The main finding is that large language models of the time were far too large for their compute budget and undertrained on data: with the FLOPs used to train Gopher, a 4x smaller model trained on 4x more data would have been preferable. Accordingly, Chinchilla (70 billion parameters, 1.3 trillion tokens) outperformed Gopher and other larger models on nearly every measured task at equal training compute; the post also predicts that, at PaLM's compute budget, a 140-billion-parameter model trained on 3 trillion tokens would be optimal.

## Practical use

Offers an empirical method and conclusions for choosing model size versus training data under a fixed compute budget, useful for planning large-scale training resource allocation; the analysis that smaller models cut inference cost is directly relevant to deployment decisions.

## Evidence and limitations

Conclusions are based on the compute range and training data of the experiments at the time (the corpus differs from PaLM's, and the post acknowledges this in its prediction); specific projections such as 140 billion parameters/3 trillion tokens are extrapolations from the method, i.e., computational predictions rather than measured results.

[Source](https://deepmind.google/blog/an-empirical-analysis-of-compute-optimal-large-language-model-training)
