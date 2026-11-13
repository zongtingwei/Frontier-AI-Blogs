---
article_id: 321aee2abb0d6fb9d480
source_content_hash: fae9ac1514a8e13ac0073cb2e0aa9741b2d2cc5f07e0cbc0ee912c5c84dacf4d
source_summary_hash: b8500646dbeb88bd9bcc159f65f4fd018489fa39381eebda037511980bfd85df
generated_at: '2026-11-13T10:47:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: When features are sparse, superposition allows compression beyond what
  a linear model would do
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: c2abec411f98fff3e52b82cb24e2a3d198db36117be54326f3f266cb2164c3e3
---

# Toy Models of Superposition

Using small ReLU networks trained on synthetic sparse data, the research shows models can represent more features than hidden dimensions via non-orthogonal directions, partially filtering interference nonlinearly—a phenomenon called superposition. Experiments and simplified theoretical analysis reveal that sparsity and feature importance drive phase transitions in representation strategies, producing varied geometric structures and monosemantic and polysemantic neurons. The authors also demonstrate absolute value computation in superposition and discuss implications for feature identification, adversarial robustness, and model safety analysis.

## Practical use

Provides reproducible experiments and an analytical framework for understanding that one neuron does not equal one concept, valuable for research on sparse representations, dictionary learning, and mechanistic interpretability.

## Evidence and limitations

Evidence comes mainly from small networks with artificially specified feature distributions; whether the geometric structures, training dynamics, and adversarial phenomena generalize to real large models remains uncertain, and the absolute value experiment does not prove arbitrary computation can be realized in superposition.

[Source](https://transformer-circuits.pub/2022/toy_model/index.html)
