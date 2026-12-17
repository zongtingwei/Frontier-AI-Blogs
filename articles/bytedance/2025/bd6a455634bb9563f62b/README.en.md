# POLARIS: A Model-Adaptive Reinforcement Learning Recipe for Small Models

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-15

POLARIS, developed by ByteDance Seed with the University of Hong Kong and Fudan University, dynamically selects difficult samples and adjusts sampling temperatures for each target model, while using YaRN length extrapolation and multi-stage long-context RL. After 700 RL steps, Qwen3-4B reached 79.4% on AIME25 and 81.2% on AIME24, which the team describes as close to Qwen3-235B. For responses exceeding 32K tokens, YaRN raised accuracy from 26% to above 50%; the methodology, data, code, and models were open-sourced.

## Practical use

It supplies reproducible methods for updating data difficulty, defining and dynamically adjusting temperature regimes, applying RoPE extrapolation, and selecting training lengths for small-model mathematical-reasoning RL experiments.

## Evidence and limitations

Conclusions are based mainly on three models, five reasoning benchmarks, and specific long-text samples. Comparable AIME performance does not imply equivalent general capability. Optimal temperatures, first-stage lengths, and data distributions vary by model, and the team explicitly states that no universal hyperparameter exists.

[Source](https://seed.bytedance.com/en/blog/seed-s-open-source-rl-recipe-makes-4b-model-rival-235b-on-math-reasoning)
