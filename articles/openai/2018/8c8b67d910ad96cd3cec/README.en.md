# Quantifying generalization in reinforcement learning

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-12-06

The article introduces CoinRun, a procedurally generated game environment that quantifies overfitting in RL agents by separating training levels from unseen test levels. OpenAI's experiments showed a generalization gap even with 16,000 training levels, and IMPALA-CNN generalized better than baseline networks. In a fixed 500-level setting, regularization, data augmentation, batch normalization, and environmental stochasticity all helped, with environmental randomness providing the largest improvement.

## Practical use

Provides a clear train/test split for RL evaluation and a fixed-level benchmark that can be used to compare network architectures, training data scale, and generalization improvement methods.

## Evidence and limitations

The conclusions come from the specific procedurally generated game and training configurations described. Agents may still overfit badly in different environments, and the article's claims about transfer to more complex tasks are expectations without validated results.

[Source](https://openai.com/index/quantifying-generalization-in-reinforcement-learning)
