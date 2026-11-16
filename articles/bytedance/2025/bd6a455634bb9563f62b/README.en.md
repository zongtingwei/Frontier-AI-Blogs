# POLARIS: ByteDance Seed's Open-Source RL Recipe Lets Qwen3-4B Approach a 235B Model on Math Reasoning

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-15

ByteDance Seed, with the University of Hong Kong and Fudan University, released the POLARIS reinforcement learning method, whose core idea is customizing data and hyperparameters to a specific model. Key elements: building and dynamically updating a hard-problem data distribution (53K items filtered from DeepScaleR-40K and AReaL-boba-106k), initializing from a 'controlled exploration zone' with staged dynamic sampling temperature adjustment (1.4 for Qwen3-4B), YaRN (factor 1.5) for length extrapolation, and training directly at maximum length (40K) rather than short-to-long. After just 700 RL steps, Qwen3-4B reached 79.4% on AIME25 and 81.2% on AIME24, surpassing some larger closed-source models; YaRN raised accuracy on answers over 32K tokens from 26% to over 50%.

## Practical use

Readers can reuse the open-sourced configurations for data construction, dynamic temperature adjustment, YaRN length extrapolation, and staged training-length choices for small-model RL math training; training scripts, data, and models are on GitHub and Hugging Face.

## Evidence and limitations

Results come from officially reported evaluations on five reasoning benchmarks such as AIME24/25, mainly covering Qwen3-4B, Qwen3-1.7B, and DeepSeek-R1-Distill-Qwen-7B. Conclusions on temperature zoning and training-length strategies derive from experiments and may need recalibration for other models, so they are not universally optimal.

[Source](https://seed.bytedance.com/en/blog/seed-s-open-source-rl-recipe-makes-4b-model-rival-235b-on-math-reasoning)
