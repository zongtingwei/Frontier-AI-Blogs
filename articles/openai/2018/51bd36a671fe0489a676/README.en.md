# Large-scale study of curiosity-driven learning

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-08-13

The summary describes a large-scale study of pure curiosity-driven RL across 54 standard benchmark environments, using prediction error as an intrinsic reward signal without external rewards. The study reported that this objective aligned with hand-engineered score objectives on many games; random features already supported performance on many benchmarks, but learned features appeared to generalize better to new levels. It also noted limits of prediction-based rewards in stochastic environments.

## Practical use

A reference for reducing hand-designed reward engineering, and a reminder that when comparing feature spaces one should check task scores, generalization to new environments, and interference from stochasticity together.

## Evidence and limitations

Only a summary was provided, without per-environment scores or statistical uncertainty. Alignment with task objectives was observed on many games only and cannot be generalized to curiosity rewards universally equaling task objectives.

[Source](https://openai.com/index/large-scale-study-of-curiosity-driven-learning)
