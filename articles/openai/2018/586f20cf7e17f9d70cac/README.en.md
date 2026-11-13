# Reinforcement learning with prediction-based rewards

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-10-31

The article introduces Random Network Distillation (RND), which rewards novel states via the prediction error of predicting the output of a fixed random network on the current observation, combined with game score to train agents. OpenAI reported a mean return of 10,000 across nine large-scale runs on Montezuma's Revenge, and in a separate set of longer runs one reached 17,500 and passed the first level. The article also distinguishes pure curiosity-driven learning from RND and discusses interference from randomness and implementation details affecting results.

## Practical use

A reference for designing exploration bonuses for sparse-reward tasks, showing how to measure novelty with a deterministic prediction target and how to separately estimate intrinsic and extrinsic reward values.

## Evidence and limitations

RND's main game scores used extrinsic reward and cannot be treated as purely reward-free learning. Level completion occurred in only some runs, and performance depended on scale, training duration, and engineering details.

[Source](https://openai.com/index/reinforcement-learning-with-prediction-based-rewards)
