# EdgeBench: Measuring Real-World Environment Learning and Discovering a New Scaling Law

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-07

ByteDance Seed released EdgeBench, an ultra-long-horizon benchmark for real-world environment learning with 134 tasks across six capability areas, each supporting at least 12 hours of continuous interaction. Based on roughly 38,000 hours of interaction, the company reports that agent environment-learning performance overall follows a log-sigmoid curve (mean R² = 0.998) and that learning speed for successive generations of frontier models roughly doubles every three months. At the time of writing, 51 tasks and the full evaluation framework had been open-sourced.

## Practical use

Useful for understanding how to evaluate agents' ability to learn continuously from environment feedback, and the trend of environment-learning speed across model generations; the open-sourced tasks and framework support reproduction and further research.

## Evidence and limitations

The learning-speed finding comes from 2-hour evaluations on 18 initially similar-performing tasks using models released between September 2025 and May 2026, and is a vendor-reported fitted result. The log-sigmoid fit reflects aggregate average trajectories with large per-task variation, so the conclusion does not directly generalize to all tasks or models.

[Source](https://seed.bytedance.com/en/blog/edgebench-measuring-real-world-environment-learning-and-discovering-a-new-scaling-law)
