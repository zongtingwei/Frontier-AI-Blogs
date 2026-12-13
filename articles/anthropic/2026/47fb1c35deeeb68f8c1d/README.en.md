# Project Pilot: Can AI control a drone?

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-24

Anthropic and Andon Labs ran Project Pilot, testing whether AI models can control a quadrotor drone to locate and track a designated person indoors, and released the Drone-Bench benchmark. The benchmark splits the task into five subtasks (reconstruction, localization, navigation, detection, tracking) with an algorithm written by a human-AI team as baseline, evaluating 15 models from three developers. Newer models improved step by step; the best, Claude Fable 5, beat the baseline on all subtasks except reconstruction and outperformed it on real-drone end-to-end detection and tracking, but could not autonomously navigate across rooms due to accumulating reconstruction error—exceeding the baseline on only three of five average scores.

## Practical use

Shows how to decompose drone surveillance tasks into reproducible evaluations and reveals specific strengths and weaknesses of frontier models in hardware control; useful for benchmark design and reliability metrics (gap between average and best single-run scores) for AI robot control.

## Evidence and limitations

Experiments have clear limits: slow drone flight, testing only in a single office floor with few people, no outdoor or crowd testing, and the baseline is neither the human floor nor the ceiling of human-AI collaboration. Andon Labs ran the evaluation without Anthropic touching Drone-Bench; results reflect model capability at evaluation time and cannot be directly extrapolated to real operational scenarios.

[Source](https://www.anthropic.com/research/project-pilot)
