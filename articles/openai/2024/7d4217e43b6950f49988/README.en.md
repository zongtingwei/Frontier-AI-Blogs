# Prover-Verifier Games improve legibility of language model outputs

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-07-17

The research trains a strong model to produce math solutions that a weak model can easily verify, alternately training the verifier and provers that respectively aim for correct solutions and convincing-but-wrong ones. The official report says optimizing only for answer correctness nearly doubled errors by time-pressed human reviewers, while game training preserved human verifiability while achieving about half the performance gain of the correctness-only approach. The result suggests solution accuracy and human checkability should be optimized together.

## Practical use

A reference for scalable oversight: incorporate weak-verifier judgments and adversarially wrong examples into training, and separately measure human verification performance.

## Evidence and limitations

The experiments involve only one grade-school math dataset and still rely on ground-truth labels; results do not directly generalize to complex open-ended tasks and do not prove the accuracy-vs-legibility trade-off is eliminated.

[Source](https://openai.com/index/prover-verifier-games-improve-legibility)
