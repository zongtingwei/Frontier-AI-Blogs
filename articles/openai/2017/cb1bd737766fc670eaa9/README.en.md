# One-Shot Imitation Learning

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-03-21

The abstract proposes a meta-learning framework for one-shot imitation learning, aiming to adapt to different instances of a new task from a single demonstration without task-specific feature engineering. During training, the network receives pairs of demonstrations from the same task and predicts actions from one full demonstration plus the current state along the other trajectory. At test time it uses a single demonstration of a new task, with soft attention supporting generalization to unseen conditions and tasks, illustrated with different block-stacking arrangements.

## Practical use

Provides a clear framework for designing data pairing, conditioning inputs, and test splits for cross-task imitation learning, helping separate task generalization from initial-state variation.

## Evidence and limitations

The abstract gives no quantitative results or physical robot validation details. Generating broadly robust policies from arbitrary demonstrations is an author outlook, and a single test demonstration does not imply a small amount of training data.

[Source](https://openai.com/index/one-shot-imitation-learning)
