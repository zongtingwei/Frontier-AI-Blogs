---
article_id: 2e9299741233c35a3e39
source_content_hash: 227253f8041c09cb88f2d5a2d2dd6a9d6f217755a78d3c455efc409541e81f11
source_summary_hash: 078c719d0793a0f8953ab794e51fd26dbfd94b01e9e53e0a006ffabf6a3790ee
generated_at: '2026-11-13T10:53:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: to investigate how and when models represent more features than they
  have dimensions.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:00+00:00'
  input_hash: cea685cd174b09ccfcc66a70839c5b5331a00bbf9ae445a4ee9dc712b988ed65
---

# Toy models of superposition

The research uses small ReLU networks trained on synthetic data with sparse features to examine how and when models represent more features than they have dimensions, a phenomenon called superposition. The abstract states that when features are sparse, superposition enables compression beyond what a linear model allows, but introduces feature interference that must be handled by nonlinear filtering.

## Practical use

Offers a conceptual reference for understanding how neural networks fit more features into limited dimensions and how compression relates to interference.

## Evidence and limitations

The text is only a short abstract; the study uses small networks on synthetic data and provides no validation on large real-world models.

[Source](https://www.anthropic.com/research/toy-models-of-superposition)
