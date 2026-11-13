---
article_id: 1a8bbcbd05a5ad8a5edb
source_content_hash: f1092b701be15a832fcd16eb459d19e924b17a4e78ce57e04c4cd0c533b7f5b1
source_summary_hash: af4145eddad468c422666e450fcfe0f94bd7168aea1c8ee8e7a58a6272e06665
generated_at: '2026-11-13T10:52:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our approach is to replace MLPs with a sparse mixture of linear transforms
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 21fdd0437032642db629a5e796e64a0670dcc5b1decc2bac6c2ee59de0d5a418
---

# Sparse mixtures of linear transforms

The article proposes replacing a model's MLP layers with sparse mixtures of linear transforms (MOLT), describing computation via conditionally activated low-rank transforms, combined with sparse autoencoders to explain layer-to-layer representation changes. In preliminary experiments, MOLT beat transcoders on reconstruction error and compute efficiency in Claude 3.5 Haiku's middle layers, and a separate eighteen-layer model experiment showed higher Jacobian correlation. The authors also demonstrate annotating transforms onto attribution graphs, with worked examples of language translation and addition.

## Practical use

Offers researchers a computation representation alternative to per-feature decomposition, with referenceable mixture-of-ranks design, mechanism faithfulness evaluation, and attribution graph integration.

## Evidence and limitations

This is an unfinished research update; reconstruction and Jacobian experiments used different models, some transforms remain hard to interpret, compositional representation capability is unverified, and overall superiority over transcoders is not established.

[Source](https://transformer-circuits.pub/2025/bulk-update/index.html)
