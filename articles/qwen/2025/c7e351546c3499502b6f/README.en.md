# QwQ-32B: Embracing the Power of Reinforcement Learning

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-06

The blog introduces QwQ-32B, a 32B-parameter reasoning model claimed to achieve performance comparable to DeepSeek-R1, which has 671B parameters (37B activated). Training started from a cold-start checkpoint: stage one applied RL with outcome-based rewards (accuracy verifier for math and a code execution server for coding), and stage two used RL with a general reward model and rule-based verifiers to improve instruction following and agent performance. The model is benchmarked on math, coding, and general problem-solving against DeepSeek-R1-Distill models and o1-mini.

## Practical use

Useful for learning the two-stage RL training scheme (outcome-based rewards replacing traditional reward models) and how agent capabilities with environmental feedback were integrated into RL; includes Transformers and DashScope usage examples, with Apache 2.0 open weights.

## Evidence and limitations

Comparability with DeepSeek-R1 is based on self-reported benchmark charts without concrete numbers in the text; RL details are relatively brief, and training data and hyperparameters are not fully disclosed in the post.

[Source](https://qwenlm.github.io/blog/qwq-32b)
