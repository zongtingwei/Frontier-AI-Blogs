---
article_id: 9a7d9f24276ac9de3ce2
source_content_hash: 7430b9e2a94d5dac77280b1fb8e84148357746238f0c0265f53a1dae813f64cc
source_summary_hash: 3dc298708c6fb8144a995369810e0bdef7b70ee9109f4403368b45b781f56699
generated_at: '2026-11-16T11:05:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: AlphaGeometry solved 25 problems under competition time limits
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:33+00:00'
  input_hash: 1855531d2bd6a3d99b03d0ab75233948037fec1b14323ea20a3bbc2e2e12324f
---

# AlphaGeometry: An Olympiad-Level AI System for Geometry

DeepMind's AlphaGeometry, published in Nature, is a neuro-symbolic system in which a language model predicts useful auxiliary constructs (points, lines, circles) and a symbolic deduction engine advances the proof, alternating in a loop. Using "symbolic deduction and traceback" on one billion random diagrams, it generated a deduplicated set of 100 million synthetic training examples without human demonstrations. On the IMO-AG-30 benchmark of geometry problems from Olympiads 2000–2022, AlphaGeometry solved 25 problems within competition time limits, approaching the human gold-medalist average of 25.9, while the prior best, Wu's method, solved 10; the authors state this suffices to pass the bronze-medal threshold for IMO 2000 and 2015.

## Practical use

A case study in combining neuro-symbolic reasoning with large-scale synthetic data; the code and model are open-sourced, useful for geometry theorem proving research or reproducing the synthetic data pipeline.

## Evidence and limitations

Applies only to geometry problems (typically two of six per Olympiad, about one-third); the gold-medalist comparison uses averages rather than individual years; solutions were machine-verified and sampled evaluations by former gold-medalist Evan Chen were positive, but generalization to broader mathematics remains a future goal.

[Source](https://deepmind.google/blog/alphageometry-an-olympiad-level-ai-system-for-geometry)
