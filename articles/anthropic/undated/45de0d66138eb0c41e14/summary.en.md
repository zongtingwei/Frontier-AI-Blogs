---
article_id: 45de0d66138eb0c41e14
source_content_hash: 5f2fcce982faaff63e8cc5ee3f55dec7c0d32e7159e3113fc658251dd7f2248f
source_summary_hash: 495835f66fc75817b4820f4b4f82b5f3b711b1508bb729afffa0e04ab8818f22
generated_at: '2026-11-13T10:52:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: composition and superposition are two different ways to allocate the
  exponential volume.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: f7bf30a386353ae8aee32e11cca28bc8a3f2e2fae9444c3cb51e3890111b97c0
---

# Distributed Representations: Composition & Superposition

Using binary-neuron encodings of color and shape, the article distinguishes two forms of distributed representation: composition, where independent features build objects and support cross-compositional generalization, and superposition, where limited neurons hold more features at the cost of harder linear readout. The authors argue the two compete for limited representational capacity, but sparse activation allows limited amounts of both to coexist, and caution that a linear probe predicting some attribute does not mean the model internally uses that attribute as a separate feature.

## Practical use

Helps readers distinguish the sources of representational compression versus compositional generalization, and offers conceptual grounding for interpreting linear-probe results and studying feature sparsity.

## Evidence and limitations

This is an informal discussion based on simplified binary encodings, claims no conceptual originality, and is not comprehensive empirical validation of real networks' representational structure.

[Source](https://transformer-circuits.pub/2023/superposition-composition/index.html)
