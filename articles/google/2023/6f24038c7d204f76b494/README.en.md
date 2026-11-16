# RT-2 translates vision-language knowledge into robot actions

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-07-28

RT-2 co-fine-tunes PaLI-X or PaLM-E on web and RT-1 robotics data, represents discretized actions as text-like tokens, and predicts actions directly from camera images. RT-1 data came from 13 robots over 17 months in an office kitchen. Across more than 6,000 trials, performance in unseen scenarios reportedly rose from RT-1's 32% to 62%, emergent-skill generalization improved more than threefold over baselines, and simulated Language Table success reached 90%; a chain-of-thought variant adds a natural-language Plan step before Action tokens.

## Practical use

It provides paradigms for action tokenization, co-fine-tuning, and visually grounded planning, plus evaluation categories for symbol understanding, reasoning, human recognition, and out-of-distribution tasks.

## Evidence and limitations

Results are limited to specific models, tasks, office-kitchen data, and simulated and real-robot evaluations; they do not establish open-world generality, safety, or long-term reliability. The 90% result is simulated, and chain-of-thought ability required a specially fine-tuned variant.

[Source](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action)
