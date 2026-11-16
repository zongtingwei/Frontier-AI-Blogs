# PLATO Learns Intuitive Physics Through Object Representations

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-07-11

The blog introduces PLATO, inspired by developmental psychology, which represents the world as objects evolving over time and predicts their future positions from past locations and interactions. Its companion Physical Concepts synthetic-video dataset applies the violation-of-expectation paradigm to solidity, object persistence, continuity, unchangeableness, and directional inertia. PLATO passed the tests, learned the concepts with as little as 28 hours of visual experience, and passed tests on unfamiliar objects from an MIT dataset subset without retraining; equally large or larger flat models without object representations did not pass every test.

## Practical use

The dataset supports concept-specific evaluation of physical understanding, while PLATO provides an experimental baseline for studying object-based inductive bias, data efficiency, and generalization to unseen objects.

## Evidence and limitations

Training and the main tests used limited synthetic videos, so PLATO's visual experience cannot be directly equated with that of two-and-a-half-month-old infants or treated as evidence of real-world physical understanding. Cross-dataset generalization covers only the MIT subset used.

[Source](https://deepmind.google/blog/intuitive-physics-learning-in-a-deep-learning-model-inspired-by-developmental-psychology)
