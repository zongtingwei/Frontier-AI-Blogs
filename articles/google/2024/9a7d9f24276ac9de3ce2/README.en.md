# AlphaGeometry: An Olympiad-Level AI System for Geometry

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-01-17

DeepMind's AlphaGeometry, published in Nature, is a neuro-symbolic system in which a language model predicts useful auxiliary constructs (points, lines, circles) and a symbolic deduction engine advances the proof, alternating in a loop. Using "symbolic deduction and traceback" on one billion random diagrams, it generated a deduplicated set of 100 million synthetic training examples without human demonstrations. On the IMO-AG-30 benchmark of geometry problems from Olympiads 2000–2022, AlphaGeometry solved 25 problems within competition time limits, approaching the human gold-medalist average of 25.9, while the prior best, Wu's method, solved 10; the authors state this suffices to pass the bronze-medal threshold for IMO 2000 and 2015.

## Practical use

A case study in combining neuro-symbolic reasoning with large-scale synthetic data; the code and model are open-sourced, useful for geometry theorem proving research or reproducing the synthetic data pipeline.

## Evidence and limitations

Applies only to geometry problems (typically two of six per Olympiad, about one-third); the gold-medalist comparison uses averages rather than individual years; solutions were machine-verified and sampled evaluations by former gold-medalist Evan Chen were positive, but generalization to broader mathematics remains a future goal.

[Source](https://deepmind.google/blog/alphageometry-an-olympiad-level-ai-system-for-geometry)
