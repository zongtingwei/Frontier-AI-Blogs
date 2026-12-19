# Quantifying Generalization in Reinforcement Learning

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-12-06

OpenAI released CoinRun, a training environment for measuring how well RL agents transfer experience to unseen levels. Nine agents were trained with PPO on training sets ranging from 100 to 16,000 levels, plus one agent with unlimited levels: overfitting was substantial below 4,000 training levels and still present at 16,000. On a fixed 500-level benchmark, L2 regularization, dropout, data augmentation, and batch normalization all narrowed the generalization gap, with environmental stochasticity giving the largest improvement; two supplementary environments, CoinRun-Platforms and RandomMazes, were also introduced, and RandomMazes still showed a clear generalization gap even with 20,000 training levels.

## Practical use

The 500-level fixed training set can be used to evaluate the test-time performance of your own RL methods and to compare how different regularization techniques and network architectures (Nature-CNN vs IMPALA-CNN) affect generalization.

## Evidence and limitations

Findings come from procedurally generated environments (CoinRun, CoinRun-Platforms, RandomMazes) and PPO training results; the blog notes the regularization methods found effective there are only indicative for more complex environments, with no validation on real tasks.

[Source](https://openai.com/index/quantifying-generalization-in-reinforcement-learning)
