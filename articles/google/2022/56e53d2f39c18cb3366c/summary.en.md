---
article_id: 56e53d2f39c18cb3366c
source_content_hash: f77f27e0b08c0b3f4ce6c855cf6c5ffb93b237ab45d9abfde6607887ca2f8709
source_summary_hash: 1ca430a1df93d038f1dba43eb250fbcda740e92981561c90b96f72a4e6f9dcc0
generated_at: '2026-11-16T11:12:15+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: After training PLATO on videos of simple physical interactions, we
  found that PLATO passed the tests
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:15+00:00'
  input_hash: 08d0d263d8d0b24cfd3c0986a667f59fd9a69870fe08068ba7822709cfae1d8f
---

# PLATO Learns Intuitive Physics Through Object Representations

The blog introduces PLATO, inspired by developmental psychology, which represents the world as objects evolving over time and predicts their future positions from past locations and interactions. Its companion Physical Concepts synthetic-video dataset applies the violation-of-expectation paradigm to solidity, object persistence, continuity, unchangeableness, and directional inertia. PLATO passed the tests, learned the concepts with as little as 28 hours of visual experience, and passed tests on unfamiliar objects from an MIT dataset subset without retraining; equally large or larger flat models without object representations did not pass every test.

## Practical use

The dataset supports concept-specific evaluation of physical understanding, while PLATO provides an experimental baseline for studying object-based inductive bias, data efficiency, and generalization to unseen objects.

## Evidence and limitations

Training and the main tests used limited synthetic videos, so PLATO's visual experience cannot be directly equated with that of two-and-a-half-month-old infants or treated as evidence of real-world physical understanding. Cross-dataset generalization covers only the MIT subset used.

[Source](https://deepmind.google/blog/intuitive-physics-learning-in-a-deep-learning-model-inspired-by-developmental-psychology)
